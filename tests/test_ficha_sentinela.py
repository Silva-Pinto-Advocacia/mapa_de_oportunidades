"""17/12/2026: ficha do concurso Radar -> Sentinela. Dados ficticios; rede e IA mockadas."""
import json, os, sys, tempfile
os.environ["DB_PATH"] = os.path.join(tempfile.mkdtemp(), "t.db")
os.environ["RADAR_FICHA_BACKFILL_AO_SUBIR"] = "0"
for k in list(os.environ):
    if k.startswith("TURSO"):
        del os.environ[k]
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import app as A  # noqa

RAIOX = {"concurso": "PMXX 2099", "banca": "Banca Ficticia", "cargo": "Soldado",
         "nota_minima_aprovacao": "50 pontos", "valor_questao": "1 ponto",
         "fase_atual": "TAF em jan/2100", "proximas_etapas": ["TAF"],
         "fontes": ["https://exemplo.invalid/edital-pmxx.pdf"], "pontos_por_disciplina": []}


def _sem_ia(monkeypatch):
    def boom(*a, **k):
        raise AssertionError("IA chamada no caminho da ficha")
    monkeypatch.setattr(A.anthropic, "Anthropic", boom)
    monkeypatch.setattr(A, "gerar_relatorio_concurso", boom)


def test_texto_simples_sem_ia(monkeypatch):
    _sem_ia(monkeypatch)
    f = A.montar_ficha({"id": 1, "nome": "PMXX 2099"}, RAIOX, "2099-01-01")
    assert f["link_edital"] == "https://exemplo.invalid/edital-pmxx.pdf"
    assert "minima: 50 pontos" in f["texto"] and "questao: 1 ponto" in f["texto"]
    assert len(f["texto"].splitlines()) <= 3


def test_envio_idempotente_e_falha_nao_quebra(monkeypatch):
    _sem_ia(monkeypatch)
    with A.db_conn() as c:
        c.execute("INSERT INTO concursos_monitorados (nome, data_criacao, raiox_json, raiox_data) VALUES (?,?,?,?)",
                  ("PMXX 2099", "x", json.dumps(RAIOX), "2099-01-01"))
        cid = c.execute("SELECT max(id) FROM concursos_monitorados").fetchone()[0]
    enviados = []
    monkeypatch.setattr(A, "_post_ficha", lambda f: enviados.append(f) or True)
    assert A.enviar_ficha(cid) == "enviada"
    assert A.enviar_ficha(cid) == "igual"
    assert A.backfill_fichas() == {"igual": 1}
    assert enviados[0]["codigo"] == "PMXX 2099"

    def falha(f):
        raise OSError("rede fora")
    monkeypatch.setattr(A, "_post_ficha", falha)
    assert A.enviar_ficha(cid, forcar=True) == "falhou"
    monkeypatch.setenv("RADAR_FICHA_SENTINELA", "0")
    assert A.enviar_ficha(cid) == "desligado"


def test_url_segue_a_base_atual_e_trava_de_backfill(monkeypatch):
    monkeypatch.setattr(A, "_comercial_base", lambda: "https://outra.invalid")
    assert A._url_ficha_sentinela() == "https://outra.invalid/api/radar/ficha-concurso"
    t1 = A._trava_backfill()
    assert t1 is not None
    assert A.backfill_fichas() == {"em_andamento": 1}   # outro processo ja faz
    t1.close()


def test_rota_backfill_exige_token(monkeypatch):
    monkeypatch.setenv("RADAR_TOKEN", "tok-ficticio")
    monkeypatch.setattr(A, "backfill_fichas", lambda forcar=False: {"ok": 1})
    c = A.app.test_client()
    assert c.post("/api/fichas/enviar-sentinela?forcar=1").status_code == 401
    assert c.post("/api/fichas/enviar-sentinela", headers={"X-Radar-Token": "tok-ficticio"}).status_code == 200

import json
import os
import subprocess
import sys
import tempfile
import unittest

AQUI = os.path.dirname(__file__)
S = os.path.join(AQUI, "..", "scripts")
EXEMPLO = os.path.join(AQUI, "..", "..", "exemplo", "arvore-exemplo.json")
sys.path.insert(0, S)
import gerar_arvore_html as H
import json_para_gedcom as G


def correr(*args):
    return subprocess.run([sys.executable, *args], capture_output=True, text=True)


class TestVivos(unittest.TestCase):
    def test_sem_datas_conta_como_vivo(self):
        p = {"id": "x", "nome": "Sem datas"}
        self.assertTrue(H.possivelmente_vivo(p, {"x": p}))

    def test_com_obito_nao_e_vivo(self):
        p = {"id": "x", "obito": {"data": "1900"}}
        self.assertFalse(H.possivelmente_vivo(p, {"x": p}))

    def test_nascido_ha_menos_de_100_anos(self):
        p = {"id": "x", "nascimento": {"data": "1990"}}
        self.assertTrue(H.possivelmente_vivo(p, {"x": p}))

    def test_nascido_ha_mais_de_100_anos_sem_obito(self):
        p = {"id": "x", "nascimento": {"data": "1850"}}
        self.assertFalse(H.possivelmente_vivo(p, {"x": p}))

    def test_sem_datas_mas_com_filho_antigo_nao_e_vivo(self):
        p = {"id": "x", "nome": "Pai"}
        f = {"id": "y", "pai": "x", "nascimento": {"data": "1800"}}
        self.assertFalse(G.possivelmente_vivo(p, {"x": p, "y": f}))


class TestScripts(unittest.TestCase):
    def test_html_nao_mostra_vivos_nem_ids(self):
        with tempfile.TemporaryDirectory() as d:
            out = os.path.join(d, "a.html")
            r = correr(os.path.join(S, "gerar_arvore_html.py"), EXEMPLO, out, "--raiz", "rita1990")
            self.assertEqual(r.returncode, 0, r.stderr)
            t = open(out, encoding="utf-8").read()
            self.assertIn("Pessoa viva", t)
            self.assertNotIn("Rita Exemplo", t)
            self.assertNotIn("rita1990", t)

    def test_html_incluir_vivos(self):
        with tempfile.TemporaryDirectory() as d:
            out = os.path.join(d, "a.html")
            r = correr(os.path.join(S, "gerar_arvore_html.py"), EXEMPLO, out, "--raiz", "rita1990", "--incluir-vivos")
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn("Rita Exemplo", open(out, encoding="utf-8").read())

    def test_html_arvore_de_cima_para_baixo(self):
        with tempfile.TemporaryDirectory() as d:
            out = os.path.join(d, "a.html")
            r = correr(os.path.join(S, "gerar_arvore_html.py"), EXEMPLO, out, "--raiz", "rita1990", "--incluir-vivos")
            self.assertEqual(r.returncode, 0, r.stderr)
            t = open(out, encoding="utf-8").read()
            self.assertIn('id="arv"', t)            # a tela da árvore
            self.assertIn('id="painel"', t)         # painel de detalhes ao clicar
            self.assertIn("Ver tudo", t)
            self.assertIn("Ver só este ramo", t)    # ver um ramo de cada vez
            self.assertIn("Só o lado", t)           # lado do pai / da mãe, com contagem
            self.assertNotIn("setPointerCapture", t)  # apanhava os cliques nos cartões

    def test_gedcom_omite_vivos_por_defeito(self):
        with tempfile.TemporaryDirectory() as d:
            out = os.path.join(d, "a.ged")
            r = correr(os.path.join(S, "json_para_gedcom.py"), EXEMPLO, out)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn("omitidas por privacidade", r.stdout)
            dados = json.load(open(EXEMPLO, encoding="utf-8"))
            dados = dados.get("pessoas", dados) if isinstance(dados, dict) else dados
            vivos = [p["nome"] for p in dados if H.possivelmente_vivo(p, {q["id"]: q for q in dados})]
            ged = open(out, encoding="utf-8").read()
            for n in vivos:
                self.assertNotIn(n, ged)

    def test_auditoria_apanha_os_erros_do_exemplo(self):
        r = correr(os.path.join(S, "auditoria_arvore.py"), EXEMPLO)
        self.assertEqual(r.returncode, 1)
        self.assertIn("erro", r.stdout.lower())


class TestFamiliaInventada(unittest.TestCase):
    def test_exemplo_publico_gera_e_audita_sem_avisos(self):
        ger = os.path.join(AQUI, "..", "..", "exemplo", "gerar_familia_inventada.py")
        pub = os.path.join(AQUI, "..", "..", "exemplo", "familia-inventada.json")
        with tempfile.TemporaryDirectory() as d:
            j = os.path.join(d, "f.json"); h = os.path.join(d, "f.html")
            self.assertEqual(correr(ger, j).returncode, 0)
            # o ficheiro publicado tem de ser o que o gerador produz hoje
            self.assertEqual(open(j, encoding="utf-8").read(), open(pub, encoding="utf-8").read())
            r = correr(os.path.join(S, "auditoria_arvore.py"), j)
            self.assertEqual(r.returncode, 0, r.stdout)
            self.assertIn("Erros: 0   Avisos: 0", r.stdout)
            r = correr(os.path.join(S, "gerar_arvore_html.py"), j, h, "--raiz", "ines1999", "--incluir-vivos")
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn("Só o lado", open(h, encoding="utf-8").read())


if __name__ == "__main__":
    unittest.main()

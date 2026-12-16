"""Render de un tramo del montaje largo de Erebus (lo usa montar_verticales.py en procesos paralelos)."""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
MONT = os.path.join(os.path.dirname(AQUI), 'MONTAJE')
sys.path.insert(0, MONT)
_mo = None


def trozo(ruta, t0, t1):
    global _mo
    if _mo is None:
        argv = sys.argv; sys.argv = ['montar.py']
        import montar
        sys.argv = argv
        _mo, _ = montar.motor()
    return _mo.render(ruta, t0, t1, crf=20)


def _parche_sustitutos():
    """Si falta una pieza de Pixabay en disco, usa una foto de la Antártida del catálogo (solo para verticales)."""
    import motor as M
    orig = M.Banco.get
    if getattr(M.Banco, '_parcheado', False):
        return

    def get(self, nombre):
        try:
            return orig(self, nombre)
        except FileNotFoundError:
            sust = ['pf17129', 'pf17146', 'pf17169', 'pf84783'][sum(map(ord, nombre)) % 4]
            print('sustituto', nombre, '->', sust, flush=True)
            return orig(self, sust)
    M.Banco.get = get; M.Banco._parcheado = True


_parche_sustitutos()

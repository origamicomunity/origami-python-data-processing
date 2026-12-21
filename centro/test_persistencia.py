"""Unidad 06 · Escribe las pruebas del proyecto. Usa solo los archivos del escenario."""
import pytest

from .ensayo import Escenario
from .repositorio import procesar_turno

# Completa esta frase con tu explicación antes de generar la entrega.
DECISION = "Los mismos datos con el mismo ID son un reintento. Si un campo cambia, se revierte la operación completa."


@pytest.fixture
def vault(tmp_path):
    """pytest prepara una carpeta diferente para cada caso, también al cambiar de medio."""
    return Escenario(tmp_path)


@pytest.mark.parametrize("medio", ["json", "sqlite"])
def test_consulta(vault, medio):
    """Dos títulos iguales. Distingue una tarea libre, una vinculada y un ID ausente."""
    with vault.repositorio(medio) as repo:
        libre = repo.consultar(72)
        asociada = repo.consultar(81)
        assert libre["id"] == 72
        assert asociada["id"] == 81
        assert libre["title"] == asociada["title"] == "Revisar diseño"
        assert libre["taller_id"] is None
        assert libre["completed"] is False
        assert asociada["taller_id"] == "T03"
        assert asociada["completed"] is True
        assert repo.consultar(999) is None


@pytest.mark.parametrize("medio", ["json", "sqlite"])
def test_reapertura(vault, medio):
    """Procesa el turno, cierra y consulta en una segunda sesión del mismo medio."""
    with vault.repositorio(medio) as repo:
        assert repo.consultar(72)["completed"] is False
        informe = procesar_turno(repo, [72, 72, 999])
        assert informe == [
            "#72 · completada · Hecha",
            "#72 · ya hecha · Hecha",
            "#999 · ausente · —",
        ]
    with vault.repositorio(medio) as otra:
        assert otra.consultar(72)["completed"] is True
        assert otra.consultar(72)["taller_id"] is None
        assert otra.consultar(81)["taller_id"] == "T03"


def test_reversion(vault):
    """La última fila falla. Deben conservarse la agenda completa y el motivo."""
    antes = vault.leer()
    with pytest.raises(ValueError, match="81"):
        vault.importar(vault.conflicto)
    assert vault.leer() == antes
    assert "81" in vault.registro.read_text(encoding="utf-8")


def test_entrega(vault):
    """Importa tres tareas, repite el lote y demuestra que puedes restaurar sin la base original."""
    assert vault.importar(vault.corregido) == (1, 3)
    final = vault.leer()
    assert len(final["tareas"]) == 8
    assert len(final["talleres"]) == 5
    por_id = {t["id"]: t for t in final["tareas"]}
    assert por_id[90]["taller_id"] == "T05"
    assert por_id[91]["completed"] is True
    assert por_id[92]["taller_id"] is None
    assert vault.importar(vault.corregido) == (0, 0)
    assert vault.leer() == final
    vault.respaldar()
    vault.base.rename(vault.base.with_suffix(".apartada"))
    assert vault.restaurar() == final

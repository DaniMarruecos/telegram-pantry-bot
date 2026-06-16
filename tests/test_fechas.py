"""Tests de la lógica de fechas. Deterministas: `hoy` siempre explícito."""

from datetime import date

from src import fechas


# --- fin_de_mes -------------------------------------------------------------


def test_fin_de_mes_mes_de_31():
    assert fechas.fin_de_mes(2027, 8) == date(2027, 8, 31)


def test_fin_de_mes_mes_de_30():
    assert fechas.fin_de_mes(2026, 4) == date(2026, 4, 30)


def test_fin_de_mes_febrero_no_bisiesto():
    assert fechas.fin_de_mes(2025, 2) == date(2025, 2, 28)


def test_fin_de_mes_febrero_bisiesto():
    assert fechas.fin_de_mes(2024, 2) == date(2024, 2, 29)


# --- sumar_meses ------------------------------------------------------------


def test_sumar_meses_recorta_a_fin_de_mes_corto():
    # 31 de enero + 1 mes no desborda a marzo: queda en el último día de febrero.
    assert fechas.sumar_meses(date(2026, 1, 31), 1) == date(2026, 2, 28)


def test_sumar_meses_cruza_anio():
    assert fechas.sumar_meses(date(2025, 12, 15), 1) == date(2026, 1, 15)


def test_sumar_meses_doce_meses_es_mismo_dia_siguiente_anio():
    assert fechas.sumar_meses(date(2026, 3, 10), 12) == date(2027, 3, 10)


def test_sumar_meses_cero():
    assert fechas.sumar_meses(date(2026, 6, 1), 0) == date(2026, 6, 1)


def test_caducidad_estimada_delega_en_sumar_meses():
    assert fechas.caducidad_estimada(date(2026, 4, 12), 3) == date(2026, 7, 12)


# --- meses_transcurridos ----------------------------------------------------


def test_meses_transcurridos_mismo_mes_es_cero():
    assert fechas.meses_transcurridos(date(2026, 6, 1), date(2026, 6, 20)) == 0


def test_meses_transcurridos_un_mes_justo():
    assert fechas.meses_transcurridos(date(2026, 5, 10), date(2026, 6, 10)) == 1


def test_meses_transcurridos_dia_no_alcanzado_redondea_abajo():
    assert fechas.meses_transcurridos(date(2026, 5, 10), date(2026, 6, 9)) == 0


def test_meses_transcurridos_futuro_es_cero():
    assert fechas.meses_transcurridos(date(2026, 8, 1), date(2026, 6, 1)) == 0


# --- dias_hasta -------------------------------------------------------------


def test_dias_hasta_futuro_positivo():
    assert fechas.dias_hasta(date(2026, 6, 8), date(2026, 6, 1)) == 7


def test_dias_hasta_hoy_es_cero():
    assert fechas.dias_hasta(date(2026, 6, 1), date(2026, 6, 1)) == 0


def test_dias_hasta_pasado_negativo():
    assert fechas.dias_hasta(date(2026, 5, 31), date(2026, 6, 1)) == -1


# --- toca_alerta_comida -----------------------------------------------------
# hoy = 2026-06-01; congelacion + 4 meses determina la caducidad estimada.


def test_alerta_comida_a_ocho_dias_no_salta():
    # congelacion 09/02 + 4 meses = 09/06 -> 8 días -> no salta
    assert not fechas.toca_alerta_comida(date(2026, 2, 9), 4, date(2026, 6, 1))


def test_alerta_comida_a_siete_dias_salta():
    # congelacion 08/02 + 4 meses = 08/06 -> 7 días -> salta
    assert fechas.toca_alerta_comida(date(2026, 2, 8), 4, date(2026, 6, 1))


def test_alerta_comida_el_mismo_dia_salta():
    # congelacion 01/02 + 4 meses = 01/06 = hoy -> salta
    assert fechas.toca_alerta_comida(date(2026, 2, 1), 4, date(2026, 6, 1))


def test_alerta_comida_ya_superada_salta():
    assert fechas.toca_alerta_comida(date(2025, 1, 1), 4, date(2026, 6, 1))


# --- toca_alerta_medicamento ------------------------------------------------


def test_alerta_medicamento_el_dia_que_caduca():
    assert fechas.toca_alerta_medicamento(date(2026, 6, 1), date(2026, 6, 1))


def test_alerta_medicamento_no_antes():
    assert not fechas.toca_alerta_medicamento(date(2026, 6, 2), date(2026, 6, 1))


def test_alerta_medicamento_no_despues():
    assert not fechas.toca_alerta_medicamento(date(2026, 5, 31), date(2026, 6, 1))


# --- medicamento_caducado ---------------------------------------------------


def test_medicamento_caducado_pasado():
    assert fechas.medicamento_caducado(date(2025, 8, 31), date(2026, 6, 1))


def test_medicamento_no_caducado_hoy():
    # Caduca hoy = aún válido (es el último día del mes/válido ese día).
    assert not fechas.medicamento_caducado(date(2026, 6, 1), date(2026, 6, 1))


def test_medicamento_no_caducado_futuro():
    assert not fechas.medicamento_caducado(date(2027, 3, 31), date(2026, 6, 1))


# --- toca_alerta_frigo ------------------------------------------------------


def test_alerta_frigo_a_un_dia_salta():
    hoy = date(2026, 6, 1)
    assert fechas.toca_alerta_frigo(date(2026, 6, 2), hoy)


def test_alerta_frigo_hoy_salta():
    hoy = date(2026, 6, 1)
    assert fechas.toca_alerta_frigo(hoy, hoy)


def test_alerta_frigo_caducado_salta():
    hoy = date(2026, 6, 1)
    assert fechas.toca_alerta_frigo(date(2026, 5, 31), hoy)


def test_alerta_frigo_a_dos_dias_no_salta():
    hoy = date(2026, 6, 1)
    assert not fechas.toca_alerta_frigo(date(2026, 6, 3), hoy)


# --- alimento_caducado ------------------------------------------------------


def test_alimento_caducado_ayer():
    hoy = date(2026, 6, 1)
    assert fechas.alimento_caducado(date(2026, 5, 31), hoy)


def test_alimento_no_caducado_hoy():
    hoy = date(2026, 6, 1)
    assert not fechas.alimento_caducado(hoy, hoy)


def test_alimento_no_caducado_futuro():
    hoy = date(2026, 6, 1)
    assert not fechas.alimento_caducado(date(2026, 6, 2), hoy)


# --- estado_alimento --------------------------------------------------------


def test_estado_alimento_con_regla_aun_valido():
    e = fechas.estado_alimento(date(2026, 4, 12), date(2026, 6, 1), meses_regla=4)
    assert e.tiene_regla
    assert not e.superado
    assert e.dias_restantes is not None and e.dias_restantes > 0
    assert e.meses_congelado == 1


def test_estado_alimento_con_regla_superado():
    e = fechas.estado_alimento(date(2025, 1, 1), date(2026, 6, 1), meses_regla=4)
    assert e.tiene_regla
    assert e.superado
    assert e.dias_restantes is not None and e.dias_restantes < 0


def test_estado_alimento_sin_regla():
    e = fechas.estado_alimento(date(2026, 3, 1), date(2026, 6, 1), meses_regla=None)
    assert not e.tiene_regla
    assert e.dias_restantes is None
    assert not e.superado
    assert e.meses_congelado == 3

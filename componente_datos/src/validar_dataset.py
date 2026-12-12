"""Controles reproducibles de calidad y consistencia de la muestra."""
import json
from pathlib import Path
import numpy as np
import pandas as pd
from generar_dataset import generar, DIAS, ROOT


def validar(df):
    red = json.loads((ROOT/'data/red_transporte.json').read_text(encoding='utf-8'))
    esperado = {(x['origen'], x['destino']):x['tiempo_base_min'] for x in red['tramos']}
    base = [esperado.get((a,b)) for a,b in zip(df.origen,df.destino)]
    controles = {
        '12500 registros': len(df)==12500,
        '1250 escenarios': df.id_escenario.nunique()==1250,
        'sin valores faltantes': not df.isna().any().any(),
        'sin duplicados completos': not df.duplicated().any(),
        'clave escenario-tramo unica': not df.duplicated(['id_escenario','tramo']).any(),
        'diez tramos por escenario': df.groupby('id_escenario').tramo.nunique().eq(10).all(),
        'tramos y pesos originales': esperado == {(a,b):w for a,b,w in [('A','B',4),('A','C',2),('C','B',1),('B','D',5),('C','D',10),('B','A',4),('C','A',2),('B','C',1),('D','B',5),('D','C',10)]} and df.tiempo_base_min.tolist()==base,
        'identificador de tramo coherente': df.tramo.eq(df.origen+'-'+df.destino).all(),
        'hora entre 5 y 22': df.hora.between(5,22).all() and np.equal(df.hora,df.hora.astype(int)).all(),
        'dia valido': df.dia_semana.isin(DIAS).all(),
        'trafico valido': df.trafico.isin([0,1,2]).all(),
        'ocupacion entre 0 y 100': df.ocupacion_pct.between(0,100).all(),
        'clima valido': df.clima.isin(['seco','lluvia']).all(),
        'tiempo objetivo positivo y finito': np.isfinite(df.tiempo_recorrido_min).all() and df.tiempo_recorrido_min.ge(.25).all(),
        'condiciones compartidas coherentes': df.groupby('id_escenario')[['hora','dia_semana','clima']].nunique().eq(1).all().all(),
        'generacion reproducible': df.equals(generar())
    }
    return {k:bool(v) for k,v in controles.items()}

if __name__=='__main__':
    df = pd.read_csv(ROOT/'data/dataset_transporte.csv')
    pruebas = validar(df)
    salida = '\n'.join(f'{"OK" if v else "FALLO"} | {k}' for k,v in pruebas.items())
    salida += f'\nTotal: {sum(pruebas.values())}/{len(pruebas)} controles aprobados\n'
    (ROOT/'resultados/validacion.txt').write_text(salida,encoding='utf-8')
    print(salida)
    if not all(pruebas.values()): raise SystemExit(1)

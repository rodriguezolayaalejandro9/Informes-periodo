import numpy as np 
import pandas as pd
from corregir_nombres import corregir_nombre

dfb = pd.read_excel('C:/Users/Admin/Desktop/GK/BASE DE DATOS 2025.xlsx', sheet_name='GK2025')
df_nombres = pd.read_excel('C:/Users/Admin/Desktop/GK/PS.xlsx', sheet_name = 'g')
df_nombres ['ESTUDIANTE'] = df_nombres ['ESTUDIANTE'].apply(corregir_nombre)
dfb['ESTUDIANTE'] = dfb['ESTUDIANTE'].apply(corregir_nombre)



dfb['CALIFICACIÓN'] = dfb['CALIFICACIÓN'].replace('H', '6')

asignaturas_1_5 = ['Biología', 'Química','Medio ambiente','Física', 
                   'Historia', 'Geografía','Participación política','Pensamiento religioso',
                   'Comunicación y sistemas simbólicos','Producción e interpretación de textos',
                   'Aritmética', 'Estadística', 'Geometría','Animaplanos', 'Dibujo técnico', 'Sistemas']

asignaturas_6_7= ['Biología','Química','Medio ambiente','Física',
                  'Historia', 'Geografía', 'Participación política','Filosofía',
                  'Comunicación y sistemas simbólicos','Producción e interpretación de textos',
                  'Aritmética','Animaplanos','Estadística', 'Geometría', 'Dibujo técnico', 'Sistemas']

asignaturas_8_9= ['Biología','Química','Medio ambiente','Física',
                  'Historia', 'Geografía', 'Participación política','Filosofía',
                  'Comunicación y sistemas simbólicos','Producción e interpretación de textos',
                  'Álgebra','Animaplanos', 'Estadística', 'Geometría', 'Dibujo técnico', 'Sistemas']

asignaturas_10=  ['Biología','Química','Medio ambiente','Física',
                  'Metodología','Ciencias económicas', 'Ciencias políticas','Filosofía',
                  'Comunicación y sistemas simbólicos','Producción e interpretación de textos',
                  'Trigonometría','Animaplanos', 'Estadística', 'Matemática financiera', 'Dibujo técnico', 'Sistemas']

asignaturas_11=  ['Química','Medio ambiente','Física',
                  'Metodología','Ciencias económicas', 'Ciencias políticas','Filosofía',
                  'Comunicación y sistemas simbólicos','Producción e interpretación de textos',
                  'Cálculo','Animaplanos', 'Estadística', 'Matemática financiera', 'Dibujo técnico', 'Sistemas']

import datetime

#######################################  IMPORTANTE CAMBIAR FECHA DE INICIO Y FINAL CADA PERIODO (año,mes,dia) ####################################

inicio = datetime.date(2025, 4, 14)
fin = datetime.date(2025, 12, 30)
rango_fechas = pd.date_range(inicio, fin)

def resaltar_celdas(valor):
    if valor == 'S ' or valor == 'A ':
        return 'background-color: grey'
    else:
        return ''
    

bloque = pd.DataFrame({'Bloque': np.repeat(['A','B','C','D'], 5)})

for i in range(len(df_nombres)):
    
    estudiante = df_nombres.iloc[i,0]
    grado = df_nombres.iloc[i,2]
    df_est = dfb[(dfb.iloc[:,2] == estudiante) & (dfb.iloc[:,3] == grado)]
    
    if grado in (1,2,3,4,5):
        
        notas_estudiante = pd.DataFrame()
        notas_estudiante_v = pd.DataFrame()
        
        for asignatura in asignaturas_1_5:
            
            
            notas_asignatura = df_est[df_est.iloc[:,5] == asignatura]
            notas_asignatura = notas_asignatura.sort_values(by=['BLOQUE', 'ETAPA'])
            notas_asignatura_v = notas_asignatura.copy()
            for i in range(len(notas_asignatura)):
                if notas_asignatura.iloc[i,0] in rango_fechas:
                    
                    if float(notas_asignatura.iloc[i,10]) > 4:
                        notas_asignatura.iloc[i,10] = str('S' + ' ')
                    
                    else:
                        notas_asignatura.iloc[i,10] = str('A' + ' ')
                
                else:
                    if float(notas_asignatura.iloc[i,10]) > 4:
                        notas_asignatura.iloc[i,10] = str('S')
                    
                    else:
                        notas_asignatura.iloc[i,10] = str('A')
            
            notas_asignatura_v = notas_asignatura_v.iloc[:, 10].to_frame()
            notas_asignatura_v.rename(columns={'CALIFICACIÓN': asignatura}, inplace=True)
            notas_estudiante_v = pd.concat([notas_estudiante_v, notas_asignatura_v.reset_index(drop=True)], axis=1)
            notas_asignatura = notas_asignatura.iloc[:, 10].to_frame()
            notas_asignatura.rename(columns={'CALIFICACIÓN': asignatura}, inplace=True)
            notas_estudiante= pd.concat([notas_estudiante, notas_asignatura.reset_index(drop=True)], axis=1)  
    
        notas_estudiante_v = pd.concat([bloque.reset_index(drop=True), notas_estudiante_v], axis=1)
        notas_estudiante = pd.concat([bloque.reset_index(drop=True), notas_estudiante], axis=1)
        nombres_columnas = notas_estudiante.columns
        informe_estudiante_v = notas_estudiante_v.transpose()
        informe_estudiante= notas_estudiante.transpose()
        informe = pd.concat([informe_estudiante_v,informe_estudiante],axis=1)
        informe.insert(20, 'Asignaturas.', nombres_columnas)
        informe.insert(0, 'Asignaturas', nombres_columnas)
        informe.reset_index(drop=True, inplace=True)
        informe = informe.rename_axis(None, axis=1)
        informe.columns = range(len(informe.columns))
        informe_c = informe.style.map(resaltar_celdas)
        informe_c.to_excel(f'C:/Users/Admin/Desktop/GK/Informes por periodo/{estudiante}.xlsx',index = False)
        
      
        
    if grado in (6,7):
        
        notas_estudiante = pd.DataFrame()
        notas_estudiante_v = pd.DataFrame()
        
        for asignatura in asignaturas_6_7:
            
            
            notas_asignatura = df_est[df_est.iloc[:,5] == asignatura]
            notas_asignatura = notas_asignatura.sort_values(by=['BLOQUE', 'ETAPA'])
            notas_asignatura_v = notas_asignatura.copy()
            for i in range(len(notas_asignatura)):
                if notas_asignatura.iloc[i,0] in rango_fechas:
                    
                    if float(notas_asignatura.iloc[i,10]) > 4:
                        notas_asignatura.iloc[i,10] = str('S' + ' ')
                    
                    else:
                        notas_asignatura.iloc[i,10] = str('A' + ' ')
                
                else:
                    if float(notas_asignatura.iloc[i,10]) > 4:
                        notas_asignatura.iloc[i,10] = str('S')
                    
                    else:
                        notas_asignatura.iloc[i,10] = str('A')
            
            notas_asignatura_v = notas_asignatura_v.iloc[:, 10].to_frame()
            notas_asignatura_v.rename(columns={'CALIFICACIÓN': asignatura}, inplace=True)
            notas_estudiante_v = pd.concat([notas_estudiante_v, notas_asignatura_v.reset_index(drop=True)], axis=1)
            notas_asignatura = notas_asignatura.iloc[:, 10].to_frame()
            notas_asignatura.rename(columns={'CALIFICACIÓN': asignatura}, inplace=True)
            notas_estudiante= pd.concat([notas_estudiante, notas_asignatura.reset_index(drop=True)], axis=1)  
    
        notas_estudiante_v = pd.concat([bloque.reset_index(drop=True), notas_estudiante_v], axis=1)
        notas_estudiante = pd.concat([bloque.reset_index(drop=True), notas_estudiante], axis=1)
        nombres_columnas = notas_estudiante.columns
        informe_estudiante_v = notas_estudiante_v.transpose()
        informe_estudiante= notas_estudiante.transpose()
        informe = pd.concat([informe_estudiante_v,informe_estudiante],axis=1)
        informe.insert(20, 'Asignaturas.', nombres_columnas)
        informe.insert(0, 'Asignaturas', nombres_columnas)
        informe.reset_index(drop=True, inplace=True)
        informe = informe.rename_axis(None, axis=1)
        informe.columns = range(len(informe.columns))
        informe_c = informe.style.map(resaltar_celdas)
        informe_c.to_excel(f'C:/Users/Admin/Desktop/GK/Informes por periodo/{estudiante}.xlsx',index = False)

        
        
    if grado in (8,9):
        
        notas_estudiante = pd.DataFrame()
        notas_estudiante_v = pd.DataFrame()
        
        for asignatura in asignaturas_8_9:
            
            
            notas_asignatura = df_est[df_est.iloc[:,5] == asignatura]
            notas_asignatura = notas_asignatura.sort_values(by=['BLOQUE', 'ETAPA'])
            notas_asignatura_v = notas_asignatura.copy()
            for i in range(len(notas_asignatura)):
                if notas_asignatura.iloc[i,0] in rango_fechas:
                    
                    if float(notas_asignatura.iloc[i,10]) > 4:
                        notas_asignatura.iloc[i,10] = str('S' + ' ')
                    
                    else:
                        notas_asignatura.iloc[i,10] = str('A' + ' ')
                
                else:
                    if float(notas_asignatura.iloc[i,10]) > 4:
                        notas_asignatura.iloc[i,10] = str('S')
                    
                    else:
                        notas_asignatura.iloc[i,10] = str('A')
            
            notas_asignatura_v = notas_asignatura_v.iloc[:, 10].to_frame()
            notas_asignatura_v.rename(columns={'CALIFICACIÓN': asignatura}, inplace=True)
            notas_estudiante_v = pd.concat([notas_estudiante_v, notas_asignatura_v.reset_index(drop=True)], axis=1)
            notas_asignatura = notas_asignatura.iloc[:, 10].to_frame()
            notas_asignatura.rename(columns={'CALIFICACIÓN': asignatura}, inplace=True)
            notas_estudiante= pd.concat([notas_estudiante, notas_asignatura.reset_index(drop=True)], axis=1)  
    
        notas_estudiante_v = pd.concat([bloque.reset_index(drop=True), notas_estudiante_v], axis=1)
        notas_estudiante = pd.concat([bloque.reset_index(drop=True), notas_estudiante], axis=1)
        nombres_columnas = notas_estudiante.columns
        informe_estudiante_v = notas_estudiante_v.transpose()
        informe_estudiante= notas_estudiante.transpose()
        informe = pd.concat([informe_estudiante_v,informe_estudiante],axis=1)
        informe.insert(20, 'Asignaturas.', nombres_columnas)
        informe.insert(0, 'Asignaturas', nombres_columnas)
        informe.reset_index(drop=True, inplace=True)
        informe = informe.rename_axis(None, axis=1)
        informe.columns = range(len(informe.columns))
        informe_c = informe.style.map(resaltar_celdas)
        informe_c.to_excel(f'C:/Users/Admin/Desktop/GK/Informes por periodo/{estudiante}.xlsx',index = False)

        
    if grado == 10:
        
        notas_estudiante = pd.DataFrame()
        notas_estudiante_v = pd.DataFrame()
        
        for asignatura in asignaturas_10:
            
            
            notas_asignatura = df_est[df_est.iloc[:,5] == asignatura]
            notas_asignatura = notas_asignatura.sort_values(by=['BLOQUE', 'ETAPA'])
            notas_asignatura_v = notas_asignatura.copy()
            for i in range(len(notas_asignatura)):
                if notas_asignatura.iloc[i,0] in rango_fechas:
                    
                    if float(notas_asignatura.iloc[i,10]) > 4:
                        notas_asignatura.iloc[i,10] = str('S' + ' ')
                    
                    else:
                        notas_asignatura.iloc[i,10] = str('A' + ' ')
                
                else:
                    if float(notas_asignatura.iloc[i,10]) > 4:
                        notas_asignatura.iloc[i,10] = str('S')
                    
                    else:
                        notas_asignatura.iloc[i,10] = str('A')
            
            notas_asignatura_v = notas_asignatura_v.iloc[:, 10].to_frame()
            notas_asignatura_v.rename(columns={'CALIFICACIÓN': asignatura}, inplace=True)
            notas_estudiante_v = pd.concat([notas_estudiante_v, notas_asignatura_v.reset_index(drop=True)], axis=1)
            notas_asignatura = notas_asignatura.iloc[:, 10].to_frame()
            notas_asignatura.rename(columns={'CALIFICACIÓN': asignatura}, inplace=True)
            notas_estudiante= pd.concat([notas_estudiante, notas_asignatura.reset_index(drop=True)], axis=1)  
    
        notas_estudiante_v = pd.concat([bloque.reset_index(drop=True), notas_estudiante_v], axis=1)
        notas_estudiante = pd.concat([bloque.reset_index(drop=True), notas_estudiante], axis=1)
        nombres_columnas = notas_estudiante.columns
        informe_estudiante_v = notas_estudiante_v.transpose()
        informe_estudiante= notas_estudiante.transpose()
        informe = pd.concat([informe_estudiante_v,informe_estudiante],axis=1)
        informe.insert(20, 'Asignaturas.', nombres_columnas)
        informe.insert(0, 'Asignaturas', nombres_columnas)
        informe.reset_index(drop=True, inplace=True)
        informe = informe.rename_axis(None, axis=1)
        informe.columns = range(len(informe.columns))
        informe_c = informe.style.map(resaltar_celdas)
        informe_c.to_excel(f'C:/Users/Admin/Desktop/GK/Informes por periodo/{estudiante}.xlsx',index = False)

        
    if grado == 11:
        
        notas_estudiante = pd.DataFrame()
        notas_estudiante_v = pd.DataFrame()
        
        for asignatura in asignaturas_11:
            
            
            notas_asignatura = df_est[df_est.iloc[:,5] == asignatura]
            notas_asignatura = notas_asignatura.sort_values(by=['BLOQUE', 'ETAPA'])
            notas_asignatura_v = notas_asignatura.copy()
            for i in range(len(notas_asignatura)):
                if notas_asignatura.iloc[i,0] in rango_fechas:
                    
                    if float(notas_asignatura.iloc[i,10]) > 4:
                        notas_asignatura.iloc[i,10] = str('S' + ' ')
                    
                    else:
                        notas_asignatura.iloc[i,10] = str('A' + ' ')
                
                else:
                    if float(notas_asignatura.iloc[i,10]) > 4:
                        notas_asignatura.iloc[i,10] = str('S')
                    
                    else:
                        notas_asignatura.iloc[i,10] = str('A')
            
            notas_asignatura_v = notas_asignatura_v.iloc[:, 10].to_frame()
            notas_asignatura_v.rename(columns={'CALIFICACIÓN': asignatura}, inplace=True)
            notas_estudiante_v = pd.concat([notas_estudiante_v, notas_asignatura_v.reset_index(drop=True)], axis=1)
            notas_asignatura = notas_asignatura.iloc[:, 10].to_frame()
            notas_asignatura.rename(columns={'CALIFICACIÓN': asignatura}, inplace=True)
            notas_estudiante= pd.concat([notas_estudiante, notas_asignatura.reset_index(drop=True)], axis=1)  
    
        notas_estudiante_v = pd.concat([bloque.reset_index(drop=True), notas_estudiante_v], axis=1)
        notas_estudiante = pd.concat([bloque.reset_index(drop=True), notas_estudiante], axis=1)
        nombres_columnas = notas_estudiante.columns
        informe_estudiante_v = notas_estudiante_v.transpose()
        informe_estudiante= notas_estudiante.transpose()
        informe = pd.concat([informe_estudiante_v,informe_estudiante],axis=1)
        informe.insert(20, 'Asignaturas.', nombres_columnas)
        informe.insert(0, 'Asignaturas', nombres_columnas)
        informe.reset_index(drop=True, inplace=True)
        informe = informe.rename_axis(None, axis=1)
        informe.columns = range(len(informe.columns))
        informe_c = informe.style.map(resaltar_celdas)
        informe_c.to_excel(f'C:/Users/Admin/Desktop/GK/Informes por periodo/{estudiante}.xlsx',index = False)
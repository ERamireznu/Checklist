#v00_stlit: 27/03/26
#-------------------------------
import streamlit as st
import pandas as pd
  
Lista_verduras = ['palta','papa','zanahoria','zapallo camote','limon','tomate','lechuga','ajo','cebolla','cebolla morada',
              'pimenton','pepino','espinaca','zapallo italiano','choclo','rabano','betarraga',
              'cilantro','perejil','brocoli','apio','hongos','rucula','aceituna',
              'aceituna morada','tomate cherry','lentejas','porotos','garbanzos',
              'maiz curagua','berenjena','esparrago','alcachofa','porotos granados','choclo porotos','albahaca']
Lista_frutas = ['platano','naranja','manzana','frutilla','pera',
              'nueces','almendra','durazno','kiwi','cereza','uva',
              'sandia','melon','pepino (fruta)','mango','chirimoya','frambuesa','arandano',
              'mora']                  
Lista_otros_comer = ['aji panka','humitas','huevos','pescado']
Lista_otros_cosas = ['colets','pastillas cloro','tierra de hoja']

All = [' ','Feria','Verduras', 'Frutas', 'Otros (comer)', 'Otras cosas', 'Casa']

dic_all = {' ':[],
           'Feria': ['platano','naranja','manzana','durazno','palta','papa','zanahoria','zapallo camote','limon','tomate','lechuga',
                     'ajo','cebolla','cebolla morada','pimenton','pepino','huevos','lentejas'],                     
    'Verduras': ['palta','papa','zanahoria','zapallo camote','limon','tomate','lechuga','ajo','cebolla','cebolla morada',
              'pimenton','pepino','espinaca','zapallo italiano','choclo','rabano','betarraga',
              'cilantro','perejil','brocoli','apio','hongos','rucula','aceituna',
              'aceituna morada','tomate cherry','lentejas','porotos','garbanzos',
              'maiz curagua','berenjena','esparrago','alcachofa','porotos granados','choclo porotos','albahaca'],
            'Frutas': ['platano','naranja','manzana','frutilla','pera','nueces','almendra','durazno','kiwi','cereza','uva',
                          'sandia','melon','pepino (fruta)','mango','chirimoya','frambuesa','arandano','mora'],                  
            'Otros (comer)': ['aji panka','humitas','huevos','pescado'],
            'Otras cosas': ['colets','pastillas cloro','tierra de hoja'],
           'Casa': ['confort', 'toalla nova', 'servilleta', 'café', 'te', 'milo', 'manzanilla (hierba)', 'atun en lata',
                    'jurel en lata', 'sal', 'azucar', 'azucar rubia', 'condimentos', 'aceite oliva', 'aceite maravilla',
                    'leche', 'yogurt bolsa', 'yogurt magda', 'jugo magda', 'jugo magda (cajitas)', 'picados magda', 'brownie',
                    'pañales', 'toallas humedas', 'hipoglos', 'jabon eucerin', 'pulpa fruta', 'cola cao pillows', 'nestum',
                    'avena', 'pan', 'mantequilla', 'jamon', 'queso', 'mermelada', 'manjar', 'queso fresco', 'longaniza',
                    'arroz', 'fideos', 'salsa de tomates', 'quinoa', 'maicena', 'harina', 'azucar flor', 'polvos royal',
                    'leche condensada', 'leche evaporada', 'crema de leche', 'papel film', 'papel aluminio', 'mayonesa',
                    'ketchup', 'carne vacuno', 'carne molida', 'pollo (pechuga)', 'hamburguesa', 'papas fritas (frescas)',
                    'vino', 'cerveza', 'bebidas', 'frutos secos', 'jabon (dove)', 'jabon alcohol gel', 'clorogel',
                    'cloro liquido', 'quix', 'detergente ropa', 'cif', 'limpiador piso (poett)', 'lisoform, lysol',
                    'esponja loza', 'paño esponja', 'virutilla loza', 'pasta dientes', 'cepillo dientes', 'fosforos']}


#start--------------------------------------------------------
st.subheader("Checklist (local version)", divider="green")
##st.write(" ")#, font=("Arial",9,"bold"), anchor="w")
colA, colB = st.columns(2)
with colA:
    sel = st.selectbox("Seleccionar lista:", All, width=300)

Lis_ch = dic_all[sel]

with colB:
    if st.checkbox('Orden alfabetico'):
        Lis_ch = sorted(dic_all[sel])    

if "selected_items" not in st.session_state:
    st.session_state.selected_items = []        

Sel_00 = []
col01, col02, col03 = st.columns(3)
for i,x in enumerate(Lis_ch):
    if len(dic_all[sel])>10:        
        long = len(dic_all[sel])//3 + 1
        with col01:
            if i+1 <= long:            
                checked = st.checkbox(x, value=x in st.session_state.selected_items, key=x)
                if checked:
                    Sel_00.append(x)
        with col02:
            if i > long and i <= 2*long:            
                checked = st.checkbox(x, value=x in st.session_state.selected_items, key=x)
                if checked:
                    Sel_00.append(x)
        with col03:
            if i > 2*long:            
                checked = st.checkbox(x, value=x in st.session_state.selected_items, key=x)
                if checked:
                    Sel_00.append(x)
        
    else:    
        checked = st.checkbox(x, value=x in st.session_state.selected_items, key=x)
        if checked:
            Sel_00.append(x)

new_note = st.text_area("Notas:", height=100)

if st.button("Aceptar", key="seleccion"):   
    st.session_state.selected_items = Sel_00
    Sel_00df = pd.DataFrame(Sel_00)
    Sel_01df = Sel_00df.style.set_properties(**{'background-color': 'lemonchiffon','color': 'black',
                                           'border-color': 'white'})
    
    st.dataframe(Sel_01df, width="content", hide_index=True,column_config={"0":'Item'}) 



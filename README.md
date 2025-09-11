#readme
# Python_Analisis_Creditos  + Power BI 📊

Proyecto en Python para analizar y validar datos de créditos bancarios a partir de un archivo CSV. 
</br>
</br>Detecta inconsistencias en saldos, fechas inválidas y permite explorar los datos de manera sencilla.
</br>
</br>Armado de un dashboard en Power Bi sobre los creditos otorgados

---

## Contenido del proyecto

- **`CreditosUno.py`** : Script principal en Python que carga el CSV, revisa fechas, saldos y muestra el análisis.
- **`creditos.csv`** : Dataset de ejemplo con información de créditos (cliente, fecha, monto y saldo).
- **`SQL consultas`** : las consutlas que estan dentro del txt son ejemplos de como se podrían extraer los mismos análisis que hacemos en Python, si los datos estuvieran en SQL (Nota: No arme una base de datos real para este proyecto porque es cortito)
- **`Power BI`** : dashboard en PowerBi sobre los creditos otorgados
---

## Funcionalidades

- Carga de datos desde un archivo CSV.
- Conversión de fechas y detección de fechas inválidas.
- Detección de saldos inconsistentes (saldo mayor que el crédito otorgado).
- Visualización rápida de las primeras filas del dataset.

---

## ¿Cómo usar?

1. Clonar el repositorio:

bash:
git clone https://github.com/romyluna/Python_Analisis_Creditos.git

2.Ir a la carpeta del proyecto:

Python_Analisis_Creditos

3.Ejecutar el script en Python:

python CreditosUno.py

---

## 🚀 Tecnologías utilizadas

- **Python** – lenguaje principal del proyecto
- **Pandas** – para manipulación y análisis de datos
- **CSV** – formato de datos utilizado
- **Power BI** – dashboard
- **SQL** – Consultas

---

## 🐍 Script Python:

![calculos-creditos](https://github.com/romyluna/Python_Analisis_Creditos/blob/main/screenshots/imagen1.PNG?raw=true)

## ⚠️ Validaciones:

- **Registros con monto negativo** - controla si en los montos hay algun valor negativo ( los montos no pueden estar en negativo)
- **Fechas fuera de rango** - controla si hay alguna fecha invalida.En este caso se escribio mal una fecha con el mes "15" 
- **Saldos inconsistentes** - calcula si hay algun saldo mayor que el monto de credito otorgado con lo cual esto seria un error no puede ser mayor el saldo que el credito que se otorgo

---

## 📊 Power BI:

![graficos-powerBi](https://github.com/romyluna/Python_Analisis_Creditos/blob/main/screenshots/imagen4.png?raw=true)

📊 **Créditos Otorgados**

Este panel de Power BI muestra un resumen del estado de los créditos otorgados, incluyendo totales, promedios y saldos pendientes, de manera visual e interactiva.

🔹 **Total y Promedio de Créditos**

Total Créditos (6 mill.): Muestra la suma total de todos los créditos otorgados.

Créditos Promedio (1,20 mill.): Indica el monto promedio de los créditos.

🔹 **Saldo Pendiente y Monto Pagado**

El gráfico de anillo/dona representa la proporción entre:

Saldo Pendiente (azul): Monto que aún resta cobrar de los créditos otorgados (5,3 mill.).

Monto Pagado (verde): Monto que ya fue abonado por los clientes (1 mill., 11,67%).

🔹 **Saldo Pendiente por Nombre**

El gráfico de barras horizontal muestra el saldo pendiente individual por cliente.

Esto permite identificar rápidamente quiénes tienen los saldos más altos pendientes.

Por ejemplo, Juan Pérez tiene el saldo pendiente más alto, mientras que María Gómez tiene el saldo menor.

🔹 **Porcentaje Pagado**

0,12 (12%) indica el porcentaje total abonado respecto al monto total de créditos otorgados.

💡 Tip de análisis:
Este panel permite monitorear de manera rápida la cartera de créditos, identificar posibles retrasos y priorizar seguimiento según los montos pendientes.

---

### 👩‍💻 Contacto
<a name="contacto"></a>

👩‍💻 Romina Olivera Luna
</br>
💌 rominalunaolivera@gmail.com
</br>
🔗 [LinkedIn
](https://www.linkedin.com/in/romina-bluna/)

[⬆️ Volver arriba](#readme)



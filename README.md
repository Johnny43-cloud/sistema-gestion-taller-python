# Sistema de Gestión de Taller en Python
![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Estado-Completado-brightgreen?style=for-the-badge)
![QA](https://img.shields.io/badge/QA_Auditado-100%25-orange?style=for-the-badge)


Aplicación de consola desarrollada en Python para administrar órdenes de servicio técnico y mecánico, con almacenamiento persistente en JSON y validaciones estrictas orientadas a calidad de software (QA).

## Funcionalidades principales

• *Registrar orden: Crea órdenes de servicio asignando un ID único autoincremental y validando datos del cliente, equipo, diagnóstico, tipo de servicio y costos.

• * Listar órdenes: Muestra el historial completo de órdenes registradas junto con el cálculo automático del total por servicio.

• * Actualizar estado: Gestiona el flujo de trabajo (pendiente → en proceso → entregado) con candado de seguridad para evitar cambios una vez entregada la orden.

• * Editar costos: Permite modificar el valor de repuestos, mano de obra o ambos en órdenes activas.

• * Buscar por cliente: Localiza órdenes mediante búsqueda parcial insensible a mayúsculas y tildes.

• * Reportes financieros: Genera un conteo de órdenes por estado y calcula el dinero cobrado, por cobrar y el total general.

• * Eliminar o cancelar orden: Permite borrar órdenes no entregadas previa confirmación del usuario (s/n).

• * Persistencia automática en JSON: Carga y guarda los cambios de forma segura en disco confirmando cada escritura exitosa.

## Validaciones y enfoque QA

Este proyecto fue auditado y endurecido para resistir entradas inválidas y fallos de entorno:

• * Control de entradas numéricas y de texto: Bloqueo de valores infinitos o no numéricos (inf, nan) mediante math.isfinite(), validación de nombres sin números ni símbolos y prevención de campos vacíos.

• * Integridad de datos y archivos: Validación de estructura y claves obligatorias al leer el archivo .json, manejo de archivos corruptos (JSONDecodeError) y captura de errores de escritura en disco (OSError).

• * Rutas absolutas: Uso de os.path para garantizar que el archivo de datos se lea y guarde siempre en la carpeta raíz del script.

• * Control de flujo seguro: Captura limpia de interrupciones por teclado (Ctrl+C / Ctrl+D) sin mostrar trazas de error en consola, y arquitectura modular bajo if __name__ == "__main__":.

## Estructura del proyecto

• * main.py: Código principal modularizado con funciones independientes por cada operación del menú y validaciones auxiliares.

• * ordenes_taller.json: Archivo de almacenamiento local generado automáticamente para conservar las órdenes.

## Cómo ejecutarlo

1. Asegúrate de tener Python 3 instalado en tu equipo o dispositivo móvil (compatible con Pydroid 3 y terminal estándar).
2. Descarga o clona este repositorio.
3. Ejecuta el archivo principal desde la terminal:
python main.py

## Autor

Johnny — GitHub: Johnny43-cloud
Enfocado en desarrollo con Python, QA Testing y Soporte Técnico TI.
## Capturas en Ejecución

### Registro de Orden
![Registro de Orden](menu_taller.png)

### Reportes del Taller
![Reportes del Taller](reporte_taller.png)

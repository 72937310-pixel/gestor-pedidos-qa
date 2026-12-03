# Gestor de Inventario y Pedidos (QA)

Proyecto académico desarrollado en Python para implementar aseguramiento de la calidad de software: pruebas unitarias automatizadas con Pytest, análisis de cobertura, gestión de defectos en GitHub Issues e integración continua con GitHub Actions.

## Funcionalidades principales
1. Registro y consulta de productos en inventario.
2. Actualización y control de stock.
3. Cálculo de totales de pedidos con descuentos escalonados e IGV (18 %).
4. Procesamiento y cancelación de pedidos con control de estado.

## Requisitos previos
- Python 3.10 o superior
- Git

## Instalación y ejecución local
```bash
git clone [https://github.com/72937310-pixel/gestor-pedidos-qa.git](https://github.com/72937310-pixel/gestor-pedidos-qa.git)
cd gestor-pedidos-qa
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
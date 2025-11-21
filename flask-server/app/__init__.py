from flask import Flask, request


def create_app(config_object=None):
    app = Flask(__name__)
    if config_object:
        app.config.from_object(config_object)

    # registrar rutas
    from . import routes
    routes.init_app(app)

    return app
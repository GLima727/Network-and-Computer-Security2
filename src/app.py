import os

# App Initialization
from . import create_app # from __init__ file
app = create_app(os.getenv("CONFIG_MODE"))

# ----------------------------------------------- #

# Applications Routes
from .restaurants import urls

# ----------------------------------------------- #
app.secret_key = 'your_secret_key_here' #TODO-GERAR ISTO PARA SER RANDOM EM TODAS AS VMS


if __name__ == "__main__":
    # To Run the Server in Terminal => flask run -h localhost -p 5000
    # To Run the Server with Automatic Restart When Changes Occurred => FLASK_DEBUG=1 flask run -h localhost -p 5000

    app.run(ssl_context=('/ssl/cert.pem', '/ssl/key.pem'))
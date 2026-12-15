# Django Ask It


## About

This is a Django app that implements a chat interface for asking questions to an AI bot.
The bot must be reachable on an OpenAI-compatible endpoint, such as with Ollama or OpenWebUI.
This app does not intend to be a general-purpose AI chat application and is instead focused
on providing an interface for asking questions to a pre-configured model over a limited range
of topics, such as asking for assistance understanding documentation that has already been made
available to the configured model. Note that this app does not set up the model, it merely
connects to it.


## System requirements

* Python 3.14


## Installation

### If installing as an app within an existing Django project

1. Use pip to install the app (first activate your virtual environment if you are using one):
```sh
pip install git+https://github.com/unt-libraries/django-askit.git
```
2. Add the app to your Django INSTALLED_APPS setting:
```py
INSTALLED_APPS = [
...
'askit',
]
```
3. Add the 3 following project settings with your own specific values, using whatever means you typically use to keep the secrets out of your project settings:
```py
ASKIT_AI_API_KEY = 'your-own-api-key'
ASKIT_AI_URL = 'your-own-open-ai-compatible-endpoint-url'
ASKIT_AI_MODEL = 'your-own-ai-model-name'
```
4. Ensure you have a database set up in your project's settings:
```py
DATABASES = {
...
}
```
5. Add django-askit's URL patterns to your project's patterns in urls.py:
```py
urlpatterns = [
    ...
    path('askit/', include('askit.urls')),
]
```
6. Use your project's manage.py to run the migrations, adding the new database tables to your database:
```sh
python manage.py migrate
```


### If developing and/or using as a standalone Django project

1. Clone the repo using git with the command below:
```sh
git clone https://github.com/unt-libraries/django-askit
```
2. Proceed with the steps in [Local development](#local-development) and/or [Production deployment with Docker](#production-deployment-with-docker).


## Local development

### Setup

1. Set up a virtual environment (TODO)
2. Install the requirements (TODO)
3. Create the secrets.json (TODO)
4. Run the initial migrations
```sh
python manage.py migrate
```


### Running the test project

1. If you have made changes to the models, you will need to generate new migrations:
```sh
python manage.py makemigrations
```
2. Then run any new migrations:
```sh
python manage.py migrate
```
3. Run the test server:
```sh
python manage.py runserver
```
4. Access the project by going to localhost:8000/ in your web browser from the same machine the test server is running on.
5. When done, you may close the running test server by pressing the control and c keys simultaneously (Ctrl+C).
6. Repeat these steps after making any further changes.


### Running the tests

TODO


## Production deployment with Docker

1. [Install Docker](https://docs.docker.com/get-docker/).
2. Copy the template secrets file to your own secrets file:
```sh
cp secrets.json.template secrets.json
```
3. Replace the stand-in values with the values appropriate for your own setup.
4. Build the Docker container (you can replace the "askit" image tag with whatever you'd like):
```sh
docker build -t askit .
```
5. Run the container, keeping the container's database file in sync with your local version using a volume (you can name the container whatever you want, just make sure the image name matches the previous step):
```sh
docker run -d -v ./db.sqlite3:/app/db.sqlite3 -p 63000:8000 --name askit_instance askit
```
6. You may now view the site at localhost:63000


### Docker compose alternative

There is also a docker-compose file included in this repo if you find using that to be easier.
1. In addition to installing Docker (linked in previous section), make sure you also have [Docker Compose](https://docs.docker.com/compose/install/).
2. Copy the template secrets file to your own secrets file:
```sh
cp secrets.json.template secrets.json
```
3. Replace the stand-in values with the values appropriate for your own setup.
4. Build and run the container (the database file is a volume and will remain synced with your local file):
```sh
docker compose up
```
5. You may now view the site at localhost:63000


## License

See LICENSE.txt


## Contributors

* [Gio Gottardi](https://github.com/somexpert)

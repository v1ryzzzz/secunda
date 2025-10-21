# Руководство по запуску

1. **Склонируйте репозиторий:**
   ```bash
   git clone https://github.com/v1ryzzzz/directory.git
   cd secunda

2. **Заполните .env**
   - В файле .env.example будут лежать данные для запуска

3. **Соберите и запустите контейнеры:**
    ```bash
   docker-compose up --build


4. **Проверка API_KEY**
   - Для всех запросов, кроме ***/organization/test_api_key/*** API_KEY не используется. Это сделано для того, чтобы облегчить проверку работоспособности. Чтоб проверить API_KEY, используйте:
   1. Для корректного: 
      ```
         curl -X 'GET' \
           'http://127.0.0.1:8000/organization/test_api_key/' \
           -H 'accept: application/json' \
           -H 'x-api-key: some_api_key'

   2. Для некорректного
      ```
         curl -X 'GET' \
           'http://127.0.0.1:8000/organization/test_api_key/' \
           -H 'accept: application/json' \
           -H 'x-api-key: bad_api_key'

5. **Откройте [Swagger-документацию](http://127.0.0.1:8000/docs)**
   - Так как в качестве id я использую uuid, для проверки запросов на основе id используйте запросы получения списка id всех организаций/зданий/деятельностей

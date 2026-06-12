#Base image
FROM python:3.11

#set working directory
WORKDIR /app

#copy requirement files
COPY requirements.txt .

#install dependencies
RUN pip install -r requirements.txt

#copy project files
COPY . .

#expose application port
EXPOSE 8000

#run fastapi app
CMD ["uvicorn", "titanic_api:app", "--host", "0.0.0.0", "--port", "8000"]

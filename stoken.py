from itsdangerous import URLSafeTimedSerializer

secret_key='s@333'

def endata(data):
    serializer=URLSafeTimedSerializer(secret_key)
    return serializer.dumps(data,salt='s@444')

def dndata(data):
    serializer=URLSafeTimedSerializer(secret_key)
    return serializer.loads(data,salt='s@444')
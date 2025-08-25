## install libraries
'''
pip install -r requirements.txt
'''

## run migrations command
'''
python manage.py makemigrations
python manage.py migrate_schemas ## for first time used --shared



'''


## start server in terminal
'''
python manage.py runserver
'''

## create tenant 
'''
python manage.py create_tenant --domain-domain=appdeft.localhost --schema_name=appdeft --name=appdeft
'''

## for python shell run command
'''
python manage.py shell
from client.model import Client, Domain
cl=Client(schema_name="bigcom",name="bigcom")
cl.save()
dm=Domain(domain="bigco.localhost",  tenant=cl,is_primary=True)
dm.save()

'''



## all end points
'''
http://bigco.localhost:8000/signup/
{
  "username": "test",
  "password": "test1234"
}

http://bigco.localhost:8000/login/
{
  "username": "test",
  "password": "test1234"
}

http://bigco.localhost:8000/home/

http://bigco.localhost:8000/logout/

http://bigco.localhost:8000/scrap_data/

http://bigco.localhost:8000/job_status/<job_id>/

'''

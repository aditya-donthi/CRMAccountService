
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Import Entitlement from your models module (update the import path as needed)
from models import Entitlement
from datetime import datetime, timedelta

'''
from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, text
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

connection_string = "mysql+mysqlconnector://crm-account-db-user:crm-account-db-pwd@localhost:3306/crm-account-db"
engine = create_engine(connection_string, echo=True)
conn = engine.connect()
conn.execute(text("CREATE TABLE IF NOT EXISTS users (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(50))"))
conn.execute(text("CREATE TABLE IF NOT EXISTS users1 (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(50), is_active BOOLEAN)"))
conn.execute(text("CREATE TABLE IF NOT EXISTS users2 (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR, is_active BOOLEAN)"))
'''

from test_service import TestService
from datetime import datetime, timedelta



t = {'support_level': 'Premium+123',
     'account_id': 1,
     'account_name': 'Acme Inc',
     'opportunity_id': 2}

e = Entitlement(**t)

engine = create_engine("mysql+mysqlconnector://CrmSupportDbUser:CrmSupportDbPwd@localhost:3306/crm-support-db", echo=True)
Session = sessionmaker(bind=engine)
session = Session()
session.add(e)
session.commit()
print('Id is:' + str(e.id))



#print(TestService.get_entitlement(1))

'''
print(TestService.create_entitlement(
    support_level="Premium+123",
    account_id=1,
    account_name="Acme Inc",
    opportunity_id=2,
    opportunity_name="Switches and SDN",
    start_date=datetime.utcnow(),
    end_date=(datetime.utcnow() + timedelta(days=730))
))

'''

'''

ts = TestService()
ts.create_entitlement(
    support_level="Premium+123",
    account_id=1,
    account_name="Acme Inc",
    opportunity_id=2,
    opportunity_name="Switches and SDN",
    start_date=datetime.utcnow(),
    end_date=(datetime.utcnow() + timedelta(days=730))
)
'''

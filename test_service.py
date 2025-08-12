

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Import Entitlement from your models module (update the import path as needed)
from models import Entitlement
from datetime import datetime, timedelta


'''
engine = create_engine("mysql+mysqlconnector://CrmSupportDbUser:CrmSupportDbPwd@localhost:3306/crm-support-db", echo=True)
Session = sessionmaker(bind=engine)
session = Session()


entitlements = []


e = Entitlement()
e.support_level = "Premium"
e.account_id = 1
e.account_name = "Acme Inc"
e.opportunity_id = 2
e.opportunity_name = "Switches and SDN"
e.start_date = datetime.utcnow().date()
e.end_date = (datetime.utcnow() + timedelta(days=730)).date()

#entitlements.append(e)

entitlements.append(Entitlement(
            support_level="Premium",
            account_id=1, account_name="Acme Inc",
            opportunity_id=1, opportunity_name="Switches and SDN",
            start_date=datetime.utcnow().date(),
            end_date=(datetime.utcnow() + timedelta(days=730)).date()
        ))

    
session.add(e)
#session.add_all(entitlements)
#session.flush()
session.commit()
'''

class TestService:


    @staticmethod
    def create_entitlement(
        support_level: str,
        account_id: int,
        account_name: str,
        opportunity_id: int,
        opportunity_name: str,
        start_date: datetime,
        end_date: datetime
    ):
        
        e = Entitlement(
            support_level=support_level,
            account_id=account_id, account_name=account_name,
            opportunity_id=opportunity_id, opportunity_name=opportunity_name,
            start_date=start_date,
            end_date=end_date
        )

        engine = create_engine("mysql+mysqlconnector://CrmSupportDbUser:CrmSupportDbPwd@localhost:3306/crm-support-db", echo=True)
        Session = sessionmaker(bind=engine)
        session = Session()
        session.add(e)
        session.commit()
        return e.id
    
    @staticmethod
    def create_entitlement_1(
       e: Entitlement
    ):
        engine = create_engine("mysql+mysqlconnector://CrmSupportDbUser:CrmSupportDbPwd@localhost:3306/crm-support-db", echo=True)
        Session = sessionmaker(bind=engine)
        session = Session()
        session.add(e)
        session.commit()
        return e.id
    
    @staticmethod
    def get_entitlement(entitlement_id: int):
        engine = create_engine("mysql+mysqlconnector://CrmSupportDbUser:CrmSupportDbPwd@localhost:3306/crm-support-db", echo=True)
        Session = sessionmaker(bind=engine)
        session = Session()
        
        entitlement = session.query(Entitlement).filter(Entitlement.id == entitlement_id).first()
        '''if not entitlement:
            return None
        
        return {
            "id": entitlement.id,
            "support_level": entitlement.support_level,
            "account_id": entitlement.account_id,
            "account_name": entitlement.account_name,
            "opportunity_id": entitlement.opportunity_id,
            "opportunity_name": entitlement.opportunity_name,
            "start_date": entitlement.start_date,
            "end_date": entitlement.end_date
        }'''
        return entitlement

    @staticmethod
    def get_entitlements_list(page: int = 1, pageSize: int = 10):
        engine = create_engine("mysql+mysqlconnector://CrmSupportDbUser:CrmSupportDbPwd@localhost:3306/crm-support-db", echo=True)
        Session = sessionmaker(bind=engine)
        session = Session()
        
        entitlements = session.query(Entitlement).offset((page - 1) * pageSize).limit(pageSize).all()
        return entitlements
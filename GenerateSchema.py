import random
from datetime import datetime, timedelta
from faker import Faker
from sqlalchemy import create_engine, Column, Integer, String, DECIMAL, ForeignKey, Text, Date, TIMESTAMP, UniqueConstraint
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship, sessionmaker

Base = declarative_base()
fake = Faker()

### MODELS ###

class BaseModel(Base):
    __abstract__ = True
    id = Column(Integer, primary_key=True, autoincrement=True)
    created_date = Column(TIMESTAMP, default=datetime.timezone.utc)
    updated_date = Column(TIMESTAMP, default=datetime.timezone.utc, onupdate=datetime.timezone.utc)

class Account(BaseModel):
    __tablename__ = 'account'
    #Id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(255))
    is_active = Column(Integer)
    country = Column(String(255))
    parent_account_id = Column(Integer, ForeignKey('account.id'), nullable=True)
    parent_account_name = Column(String(255))
    sector = Column(String(255))
    #CreatedDate = Column(TIMESTAMP)
    #UpdatedDate = Column(TIMESTAMP)

    # Relationships
    parent = relationship("Account", remote_side=["id"], back_populates="children")
    children = relationship("Account", back_populates="parent", cascade="all, delete")
    contacts = relationship("Contact", back_populates="account", cascade="all, delete-orphan")
    #opportunities = relationship("Opportunity", back_populates="account", cascade="all, delete-orphan")
    #entitlements = relationship("Entitlement", back_populates="account", cascade="all, delete-orphan")

class Contact(BaseModel):
    __tablename__ = 'contact'
    #Id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(255))
    first_name = Column(String(255))
    last_name = Column(String(255))
    email = Column(String(255))
    account_id = Column(Integer, ForeignKey('account.id'))
    account_name = Column(String(255))
    is_active = Column(Integer)
    #CreatedDate = Column(TIMESTAMP)
    #UpdatedDate = Column(TIMESTAMP)

    # Relationships
    account = relationship("Account", back_populates="contacts")
    #opportunities = relationship("Opportunity", back_populates="contact", cascade="all, delete-orphan")
    #cases = relationship("Case", back_populates="contact", cascade="all, delete-orphan")

class Opportunity(BaseModel):
    __tablename__ = 'opportunity'
    #Id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(10), unique=True)
    title = Column(String(500))
    stage = Column(String(255))
    total_price = Column(DECIMAL(12, 2))
    account_id = Column(Integer) #Column(Integer, ForeignKey('account.Id'))
    account_name = Column(String(255))
    #CreatedDate = Column(TIMESTAMP)
    #UpdatedDate = Column(TIMESTAMP)
    lost_reason = Column(String(255))
    contact_id = Column(Integer) #Column(Integer, ForeignKey('contact.Id'))
    contact_name = Column(String(255))

    # Relationships
    #account = relationship("Account", back_populates="opportunities")
    #contact = relationship("Contact", back_populates="opportunities")
    opportunity_products = relationship("OpportunityProduct", back_populates="opportunity", cascade="all, delete-orphan")
    opportunity_notes = relationship("OpportunityNote", back_populates="opportunity", cascade="all, delete-orphan")
    #entitlement = relationship("Entitlement", back_populates="opportunity", uselist=False)

class Product(BaseModel):
    __tablename__ = 'product'
    #Id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(255))
    price = Column(DECIMAL(12, 2))
    is_active = Column(Integer)
    #CreatedDate = Column(TIMESTAMP)
    #UpdatedDate = Column(TIMESTAMP)
    product_type = Column(String(255))
    sku = Column(String(10))

    # Relationships
    opportunity_products = relationship("OpportunityProduct", back_populates="product", cascade="all, delete-orphan")
    #cases = relationship("Case", back_populates="product", cascade="all, delete-orphan")

class OpportunityProduct(BaseModel):
    __tablename__ = 'opportunity_product'
    #Id = Column(Integer, primary_key=True, autoincrement=True)
    quantity = Column(Integer)
    price = Column(DECIMAL(12, 2))
    total_price = Column(DECIMAL(12, 2))
    product_id = Column(Integer, ForeignKey('product.id'))
    product_name = Column(String(255))
    opportunity_id = Column(Integer, ForeignKey('opportunity.id'))
    opportunity_name = Column(String(10))
    #CreatedDate = Column(TIMESTAMP)
    #UpdatedDate = Column(TIMESTAMP)

    # Relationships
    product = relationship("Product", back_populates="opportunity_products")
    opportunity = relationship("Opportunity", back_populates="opportunity_products")

class OpportunityNote(BaseModel):
    __tablename__ = 'opportunity_note'
    #Id = Column(Integer, primary_key=True, autoincrement=True)
    note = Column(Text)
    opportunity_id = Column(Integer, ForeignKey('opportunity.id'))
    opportunity_name = Column(String(10))
    #CreatedDate = Column(TIMESTAMP)
    #UpdatedDate = Column(TIMESTAMP)

    # Relationships
    opportunity = relationship("Opportunity", back_populates="opportunity_notes")

class Entitlement(BaseModel):
    __tablename__ = 'entitlement'
    #Id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(10), unique=True)
    support_level = Column(String(255))
    account_id = Column(Integer) #Column(Integer, ForeignKey('account.Id'))
    account_name = Column(String(255))
    opportunity_id = Column(Integer) #Column(Integer, ForeignKey('opportunity.Id'))
    opportunity_name = Column(String(10))
    start_date = Column(Date)
    end_date = Column(Date)
    #CreatedDate = Column(TIMESTAMP)
    #UpdatedDate = Column(TIMESTAMP)

    # Relationships
    #account = relationship("Account", back_populates="entitlements")
    #opportunity = relationship("Opportunity", back_populates="entitlement")
    tickets = relationship("Ticket", back_populates="entitlement", cascade="all, delete-orphan")

class Ticket(BaseModel):
    __tablename__ = 'ticket'
    #Id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(10), unique=True)
    subject = Column(String(500))
    status = Column(String(255))
    description = Column(Text)
    issue_type = Column(String(255))
    product_id = Column(Integer) #Column(Integer, ForeignKey('product.Id'))
    product_name = Column(String(255))
    entitlement_id = Column(Integer, ForeignKey('entitlement.id'))
    entitlement_name = Column(String(10))
    #CreatedDate = Column(TIMESTAMP)
    #UpdatedDate = Column(TIMESTAMP)
    contact_id = Column(Integer) #Column(Integer, ForeignKey('contact.Id'))
    contact_name = Column(String(255))

    # Relationships
    #product = relationship("Product", back_populates="cases")
    entitlement = relationship("Entitlement", back_populates="tickets")
    #contact = relationship("Contact", back_populates="cases")
    ticket_comments = relationship("TicketComment", back_populates="ticket", cascade="all, delete-orphan")

class TicketComment(BaseModel):
    __tablename__ = 'ticket_comment'
    #Id = Column(Integer, primary_key=True, autoincrement=True)
    ticket_id = Column(Integer, ForeignKey('ticket.id'))
    ticket_name = Column(String(10))
    comment = Column(Text)
    #CreatedDate = Column(TIMESTAMP)
    #UpdatedDate = Column(TIMESTAMP)

    # Relationships
    ticket = relationship("Ticket", back_populates="ticket_comments")



### DATABASE SETUP ###
engine = create_engine('mysql+pymysql://username:password@localhost:3306/yourdb')

accountEngine = create_engine("mysql+mysqlconnector://crm-account-db-user:crm-account-db-pwd@localhost:3306/crm-account-db")
salesEngine = create_engine("mysql+mysqlconnector://crm-sales-db-user:crm-sales-db-pwd@localhost:3306/crm-sales-db")
supportEngine = create_engine("mysql+mysqlconnector://crm-support-db-user:crm-support-db-pwd@localhost:3306/crm-support-db")

Session = sessionmaker(bind=engine)
session = Session()
Base.metadata.drop_all(engine)
Base.metadata.create_all(engine)


### SAMPLE DATA GENERATION ###
def random_date():
    return fake.date_time_between(start_date='-2y', end_date='now')

support_levels = ["Base 12 Months", "Base 24 Months", "Premium 12 Months", "Premium 24 Months"]
stages = ["Prospecting", "Negotiation", "Closed Won", "Closed Lost"]
issue_types = ["Hardware Failure", "Connectivity", "Configuration", "Performance"]

accounts = [Account(
    Name=fake.company(),
    IsActive=1,
    Country=fake.country(),
    Sector=random.choice(["Public", "Private"]),
    CreatedDate=random_date(),
    UpdatedDate=random_date()
) for _ in range(100)]
session.add_all(accounts)
session.commit()

contacts = []
for _ in range(250):
    first = fake.first_name()
    last = fake.last_name()
    acc = random.choice(accounts)
    contacts.append(Contact(
        FullName=f"{first} {last}",
        FirstName=first,
        LastName=last,
        Email=fake.email(),
        AccountId=acc.Id,
        AccountName=acc.Name,
        IsActive=1,
        CreatedDate=random_date(),
        UpdatedDate=random_date()
    ))
session.add_all(contacts)
session.commit()

products = []
for i in range(10):
    products.append(Product(
        Name=f"HW-{fake.word()}-{i}",
        Price=random.randint(100, 10000),
        IsActive=1,
        ProductType="Hardware",
        SKU=f"HW{i:04}",
        CreatedDate=random_date(),
        UpdatedDate=random_date()
    ))
for sl in support_levels:
    products.append(Product(
        Name=sl,
        Price=0 if "Base" in sl else random.randint(500, 2000),
        IsActive=1,
        ProductType="Support",
        SKU=f"SUP{random.randint(1000,9999)}",
        CreatedDate=random_date(),
        UpdatedDate=random_date()
    ))
session.add_all(products)
session.commit()

opportunities = []
for i in range(500):
    acc = random.choice(accounts)
    con = random.choice(contacts)
    name = f"OPP-{100000+i}"
    opp = Opportunity(
        Name=name,
        Title=fake.bs(),
        Stage=random.choice(stages),
        TotalPrice=0,
        AccountId=acc.Id,
        AccountName=acc.Name,
        ContactId=con.Id,
        ContactFullName=con.FullName,
        CreatedDate=random_date(),
        UpdatedDate=random_date(),
        LostReason=None if "Closed Won" else fake.sentence()
    )
    opportunities.append(opp)
session.add_all(opportunities)
session.commit()

opportunity_products = []
for _ in range(1500):
    opp = random.choice(opportunities)
    prod = random.choice(products)
    qty = random.randint(1, 5)
    price = float(prod.Price)
    opportunity_products.append(OpportunityProduct(
        Quantity=qty,
        Price=price,
        TotalPrice=qty * price,
        ProductId=prod.Id,
        ProductName=prod.Name,
        OpportunityId=opp.Id,
        OpportunityName=opp.Name,
        CreatedDate=random_date(),
        UpdatedDate=random_date()
    ))
session.add_all(opportunity_products)
session.commit()

opportunity_notes = [OpportunityNote(
    Note=fake.paragraph(),
    OpportunityId=random.choice(opportunities).Id,
    OpportunityName=random.choice(opportunities).Name,
    CreatedDate=random_date(),
    UpdatedDate=random_date()
) for _ in range(1000)]
session.add_all(opportunity_notes)
session.commit()

entitlements = []
for i, opp in enumerate(opportunities[:500]):
    acc = [a for a in accounts if a.Id == opp.AccountId][0]
    support = random.choice([p for p in products if p.ProductType == "Support"])
    start = datetime.today().date()
    end = start + timedelta(days=365)
    entitlements.append(Entitlement(
        EntitlementNumber=f"ENT-{100000+i}",
        SupportLevel=support.Name,
        AccountId=acc.Id,
        AccountName=acc.Name,
        OpportunityId=opp.Id,
        OpportunityName=opp.Name,
        StartDate=start,
        EndDate=end,
        CreatedDate=random_date(),
        UpdatedDate=random_date()
    ))
session.add_all(entitlements)
session.commit()

cases = []
for i in range(750):
    con = random.choice(contacts)
    ent = random.choice(entitlements)
    prod = random.choice(products)
    cases.append(Case(
        Name=f"CAS-{100000+i}",
        Subject=fake.catch_phrase(),
        Status=random.choice(["Open", "Closed", "Pending"]),
        Description=fake.text(),
        IssueType=random.choice(issue_types),
        ProductId=prod.Id,
        ProductName=prod.Name,
        EntitlementId=ent.Id,
        EntitlementNumber=ent.EntitlementNumber,
        CreatedDate=random_date(),
        UpdatedDate=random_date(),
        ContactId=con.Id,
        ContactFullName=con.FullName
    ))
session.add_all(cases)
session.commit()

case_comments = [CaseComment(
    CaseId=random.choice(cases).Id,
    CaseName=random.choice(cases).Name,
    Comment=fake.sentence(),
    CreatedDate=random_date(),
    UpdatedDate=random_date()
) for _ in range(1500)]
session.add_all(case_comments)
session.commit()

print("✅ All data inserted successfully.")

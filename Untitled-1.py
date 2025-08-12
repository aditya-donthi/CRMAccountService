
from sqlalchemy import (
    Column, Integer, String, Boolean, ForeignKey, DateTime, Text, DECIMAL, Date, create_engine
)
from sqlalchemy.orm import relationship, sessionmaker, declarative_base
from datetime import datetime, timedelta
import random
import faker

Base = declarative_base()
fake = faker.Faker()


class BaseModel(Base):
    __abstract__ = True
    id = Column(Integer, primary_key=True, autoincrement=True)
    created_date = Column(DateTime, default=datetime.utcnow)
    updated_date = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class Account(BaseModel):
    __tablename__ = 'account'
    name = Column(String(255))
    is_active = Column(Boolean)
    country = Column(String(255))
    parent_account_id = Column(Integer, ForeignKey('account.id'))
    parent_account = relationship('Account', remote_side='Account.id', backref='child_accounts')
    parent_account_name = Column(String(255))
    sector = Column(String(255))
    contacts = relationship('Contact', back_populates='account')
    opportunities = relationship('Opportunity', back_populates='account')
    entitlements = relationship('Entitlement', back_populates='account')


class Contact(BaseModel):
    __tablename__ = 'contact'
    name = Column(String(255))
    first_name = Column(String(255))
    last_name = Column(String(255))
    email = Column(String(255))
    account_id = Column(Integer, ForeignKey('account.id'))
    account = relationship('Account', back_populates='contacts')
    account_name = Column(String(255))
    is_active = Column(Boolean)
    opportunities = relationship('Opportunity', back_populates='contact')
    tickets = relationship('Ticket', back_populates='contact')


class Opportunity(BaseModel):
    __tablename__ = 'opportunity'
    name = Column(String(10), unique=True)
    title = Column(String(500))
    stage = Column(String(255))
    total_price = Column(DECIMAL(12, 2))
    account_id = Column(Integer, ForeignKey('account.id'))
    account = relationship('Account', back_populates='opportunities')
    account_name = Column(String(255))
    contact_id = Column(Integer, ForeignKey('contact.id'))
    contact = relationship('Contact', back_populates='opportunities')
    contact_name = Column(String(255))
    lost_reason = Column(String(255))
    products = relationship('OpportunityProduct', back_populates='opportunity')
    notes = relationship('OpportunityNote', back_populates='opportunity')
    entitlement = relationship('Entitlement', back_populates='opportunity', uselist=False)


class Product(BaseModel):
    __tablename__ = 'product'
    name = Column(String(255))
    price = Column(DECIMAL(12, 2))
    is_active = Column(Boolean)
    product_type = Column(String(255))
    sku = Column(String(10))
    opportunity_products = relationship('OpportunityProduct', back_populates='product')
    tickets = relationship('Ticket', back_populates='product')


class OpportunityProduct(BaseModel):
    __tablename__ = 'opportunity_product'
    quantity = Column(Integer)
    price = Column(DECIMAL(12, 2))
    total_price = Column(DECIMAL(12, 2))
    product_id = Column(Integer, ForeignKey('product.id'))
    product = relationship('Product', back_populates='opportunity_products')
    product_name = Column(String(255))
    opportunity_id = Column(Integer, ForeignKey('opportunity.id'))
    opportunity = relationship('Opportunity', back_populates='products')
    opportunity_name = Column(String(10))


class OpportunityNote(BaseModel):
    __tablename__ = 'opportunity_note'
    body = Column(Text)
    opportunity_id = Column(Integer, ForeignKey('opportunity.id'))
    opportunity = relationship('Opportunity', back_populates='notes')
    opportunity_name = Column(String(10))


class Entitlement(BaseModel):
    __tablename__ = 'entitlement'
    name = Column(String(10), unique=True)
    support_level = Column(String(255))
    account_id = Column(Integer, ForeignKey('account.id'))
    account = relationship('Account', back_populates='entitlements')
    account_name = Column(String(255))
    opportunity_id = Column(Integer, ForeignKey('opportunity.id'))
    opportunity = relationship('Opportunity', back_populates='entitlement')
    opportunity_name = Column(String(10))
    start_date = Column(Date)
    end_date = Column(Date)
    tickets = relationship('Ticket', back_populates='entitlement')


class Ticket(BaseModel):
    __tablename__ = 'ticket'
    name = Column(String(10), unique=True)
    subject = Column(String(500))
    status = Column(String(255))
    description = Column(Text)
    issue_type = Column(String(255))
    product_id = Column(Integer, ForeignKey('product.id'))
    product = relationship('Product', back_populates='tickets')
    product_name = Column(String(255))
    entitlement_id = Column(Integer, ForeignKey('entitlement.id'))
    entitlement = relationship('Entitlement', back_populates='tickets')
    entitlement_name = Column(String(10))
    contact_id = Column(Integer, ForeignKey('contact.id'))
    contact = relationship('Contact', back_populates='tickets')
    contact_name = Column(String(255))
    comments = relationship('TicketComment', back_populates='ticket')


class TicketComment(BaseModel):
    __tablename__ = 'ticket_comment'
    ticket_id = Column(Integer, ForeignKey('ticket.id'))
    ticket = relationship('Ticket', back_populates='comments')
    ticket_name = Column(String(10))
    body = Column(Text)


# Setup the database
engine = create_engine("mysql+mysqlconnector://crm-account-db-user:crm-account-db-pwd@localhost:3306/crm-account-db", echo=True)
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)
session = Session()

# Sample data generation
def generate_sample_data():
    hardware_products = [Product(name=f"HW-{i}", price=random.uniform(100, 5000), is_active=True,
                                 product_type="hardware", sku=f"HW{i:03}") for i in range(10)]
    support_levels = ["Base 12 Months", "Base 24 Months", "Premium 12 Months", "Premium 24 Months"]
    support_products = [Product(name=sl, price=0 if "Base 12" in sl else random.uniform(100, 1000),
                                is_active=True, product_type="support", sku=f"SUP{i:03}") for i, sl in enumerate(support_levels)]

    session.add_all(hardware_products + support_products)
    session.flush()
    products = hardware_products + support_products

    accounts = [Account(name=fake.company(), is_active=True, country=fake.country(),
                        sector=random.choice(["Public", "Private"])) for _ in range(100)]
    session.add_all(accounts)
    session.flush()

    contacts = []
    for _ in range(250):
        acc = random.choice(accounts)
        first_name = fake.first_name()
        last_name = fake.last_name()
        contacts.append(Contact(first_name=first_name, last_name=last_name, name=f"{first_name} {last_name}",
                                email=fake.email(), account=acc, account_name=acc.name, is_active=True))
    session.add_all(contacts)
    session.flush()

    opportunities = []
    for i in range(500):
        acc = random.choice(accounts)
        contact = random.choice(contacts)
        opp_name = f"OPP-{100000 + i}"
        opportunities.append(Opportunity(name=opp_name, title=fake.catch_phrase(),
                                         stage=random.choice(["Open", "Closed Won", "Closed Lost"]),
                                         total_price=0, account=acc, account_name=acc.name,
                                         contact=contact, contact_name=contact.name))
    session.add_all(opportunities)
    session.flush()

    opp_products = []
    for _ in range(1500):
        opp = random.choice(opportunities)
        prod = random.choice(hardware_products)
        quantity = random.randint(1, 5)
        total_price = quantity * float(prod.price)
        opp_products.append(OpportunityProduct(
            opportunity=opp, opportunity_name=opp.name,
            product=prod, product_name=prod.name,
            quantity=quantity, price=prod.price,
            total_price=total_price
        ))
        opp.total_price += total_price
    session.add_all(opp_products)

    for opp in opportunities:
        prod = random.choice(support_products)
        opp_prod = OpportunityProduct(
            opportunity=opp, opportunity_name=opp.name,
            product=prod, product_name=prod.name,
            quantity=1, price=prod.price,
            total_price=prod.price
        )
        opp.total_price += float(prod.price)
        session.add(opp_prod)

    session.flush()

    notes = [OpportunityNote(body=fake.text(), opportunity=opp, opportunity_name=opp.name)
             for opp in random.choices(opportunities, k=1000)]
    session.add_all(notes)

    entitlements = []
    for i, opp in enumerate(opportunities[:500]):
        ent_name = f"ENT-{100000 + i}"
        support_level = random.choice(support_levels)
        entitlements.append(Entitlement(
            name=ent_name, support_level=support_level,
            account=opp.account, account_name=opp.account.name,
            opportunity=opp, opportunity_name=opp.name,
            start_date=datetime.utcnow().date(),
            end_date=(datetime.utcnow() + timedelta(days=365)).date()
        ))
    session.add_all(entitlements)
    session.flush()

    tickets = []
    for i in range(750):
        ent = random.choice(entitlements)
        prod = random.choice(products)
        contact = random.choice(contacts)
        tkt_name = f"TKT-{100000 + i}"
        tickets.append(Ticket(
            name=tkt_name, subject=fake.sentence(),
            status=random.choice(["Open", "In Progress", "Closed"]),
            description=fake.paragraph(nb_sentences=3),
            issue_type=random.choice(["Bug", "Request", "Inquiry"]),
            product=prod, product_name=prod.name,
            entitlement=ent, entitlement_name=ent.name,
            contact=contact, contact_name=contact.name
        ))
    session.add_all(tickets)
    session.flush()

    comments = [TicketComment(ticket=tkt, ticket_name=tkt.name, body=fake.sentence())
                for tkt in random.choices(tickets, k=1500)]
    session.add_all(comments)

    session.commit()

generate_sample_data()
print("Sample data generated and inserted into crm.db")

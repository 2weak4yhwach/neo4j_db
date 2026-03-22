from neomodel import StructuredNode, StringProperty, RelationshipTo

class Role(StructuredNode):
    name = StringProperty(unique_index=True, required=True)
    lane = StringProperty()

class Item(StructuredNode):
    name = StringProperty(unique_index=True, required=True)
    stat = StringProperty()

class Emblem(StructuredNode):
    name = StringProperty(unique_index=True, required=True)
    talent = StringProperty()

class Hero(StructuredNode):
    name = StringProperty(unique_index=True, required=True)
    type = StringProperty()
    
    # Define relationships moving outward from the Hero
    has_role = RelationshipTo(Role, 'HAS_ROLE')
    equips = RelationshipTo(Item, 'EQUIPS')
    uses_emblem = RelationshipTo(Emblem, 'USES_EMBLEM')

class Player(StructuredNode):
    name = StringProperty(unique_index=True, required=True)
    rank = StringProperty()
    
    # Define the relationship moving outward from the Player
    mains = RelationshipTo(Hero, 'MAINS')
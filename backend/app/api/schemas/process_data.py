"""Marshmallow schemas for API serialization"""
from marshmallow import Schema, fields

class MiningDataSchema(Schema):
    """Schema for MiningData model"""
    id = fields.Int(dump_only=True)
    timestamp = fields.DateTime(required=True)
    iron_feed = fields.Float(allow_none=True)
    silica_feed = fields.Float(allow_none=True)
    starch_flow = fields.Float(allow_none=True)
    amina_flow = fields.Float(allow_none=True)
    ore_pulp_flow = fields.Float(allow_none=True)
    ore_pulp_ph = fields.Float(allow_none=True)
    ore_pulp_density = fields.Float(allow_none=True)
    iron_concentrate = fields.Float(allow_none=True)
    silica_concentrate = fields.Float(allow_none=True)
    recovery = fields.Float(allow_none=True)
    
    class Meta:
        ordered = True


class MiningDataListSchema(Schema):
    """Simplified schema for list views"""
    id = fields.Int()
    timestamp = fields.DateTime()
    iron_feed = fields.Float()
    iron_concentrate = fields.Float()
    recovery = fields.Float()

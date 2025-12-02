"""Marshmallow schemas for KPI responses"""
from marshmallow import Schema, fields

class KPIValueSchema(Schema):
    """Schema for a single KPI value"""
    value = fields.Float(required=True)
    unit = fields.Str(required=True)
    period = fields.Str(required=True)
    metadata = fields.Dict(load_default=dict)

class KPIDashboardSchema(Schema):
    """Schema for dashboard with multiple KPIs"""
    recovery = fields.Nested(KPIValueSchema)
    availability = fields.Nested(KPIValueSchema)
    energy_consumption = fields.Nested(KPIValueSchema)
    tph = fields.Nested(KPIValueSchema)

class KPITrendPointSchema(Schema):
    """Schema for a single point in a KPI trend"""
    date = fields.Str(required=True)
    value = fields.Float(required=True)

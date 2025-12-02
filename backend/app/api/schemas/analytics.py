"""Marshmallow schemas for analytics responses"""
from marshmallow import Schema, fields

class AnalyticsExploreSchema(Schema):
    """Schema for exploratory analysis response"""
    success = fields.Bool(required=True)
    shape = fields.Dict()
    columns = fields.List(fields.Str())
    dtypes = fields.Dict()
    nulls = fields.Dict()
    statistics = fields.Dict()
    correlations = fields.Dict()
    preview = fields.List(fields.Dict())
    error = fields.Str(allow_none=True)

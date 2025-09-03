from marshmallow import Schema, fields, validate

class ItemSchema(Schema):
    item_id = fields.Str(required=True, validate=validate.Length(equal=36))
    name = fields.Str(required=True, validate=validate.Length(min=1))

class CreateItemSchema(Schema):
    name = fields.Str(required=True, validate=validate.Length(min=1))
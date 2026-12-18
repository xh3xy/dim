from ninja import Schema
from pydantic import ConfigDict
from pydantic.alias_generators import to_camel


class DimResponseSchema(Schema):
    model_config = ConfigDict(
        alias_generator=to_camel,
        populate_by_name=True,
    )

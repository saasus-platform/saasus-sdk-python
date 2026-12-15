# MeteringUnitLimit


## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**metering_unit_name** | **str** | Name of an existing metering unit | 
**upper_count** | **int** | Usage limit for the metering unit | 

## Example

```python
from saasus_sdk_python.src.pricing.models.metering_unit_limit import MeteringUnitLimit

# TODO update the JSON string below
json = "{}"
# create an instance of MeteringUnitLimit from a JSON string
metering_unit_limit_instance = MeteringUnitLimit.from_json(json)
# print the JSON string representation of the object
print MeteringUnitLimit.to_json()

# convert the object into a dict
metering_unit_limit_dict = metering_unit_limit_instance.to_dict()
# create an instance of MeteringUnitLimit from a dict
metering_unit_limit_form_dict = metering_unit_limit.from_dict(metering_unit_limit_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



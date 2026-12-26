# PkceSettings

PKCE settings for hosted login.

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**pkce_required** | **bool** | Whether PKCE is required at hosted login entry. Required when updating PKCE settings; defaults to false for unconfigured environments. | 
**pkce_start_url** | **str** | HTTP(S) URL where the application starts PKCE. Required when updating PKCE settings. An empty string uses callback_url. | 

## Example

```python
from saasus_sdk_python.src.auth.models.pkce_settings import PkceSettings

# TODO update the JSON string below
json = "{}"
# create an instance of PkceSettings from a JSON string
pkce_settings_instance = PkceSettings.from_json(json)
# print the JSON string representation of the object
print PkceSettings.to_json()

# convert the object into a dict
pkce_settings_dict = pkce_settings_instance.to_dict()
# create an instance of PkceSettings from a dict
pkce_settings_form_dict = pkce_settings.from_dict(pkce_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



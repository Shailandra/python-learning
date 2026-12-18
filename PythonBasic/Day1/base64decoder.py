import base64

encoded_str = "SGVsbG8sIHdvcmxkIQ=="
# Decode Base64 into raw bytes, then convert to a UTF-8 string
decoded_bytes = base64.b64decode(encoded_str).decode("utf-8")
# decoded_str = decoded_bytes.decode("utf-8")

print(decoded_bytes) 
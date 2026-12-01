import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


response = requests.get(f"{BASE_URL}/users")
if response.status_code == 200:
    users = response.json()
    for user in users[:5]:
        print(f"{user['id']} - {user['name']} - {user['email']}")

# 2. POST request (Create a new post)
post_data = {
    "title": "python learning",
    "body": "learning REST API using Python",
    "userId": 1,
}
response = requests.post(f"{BASE_URL}/posts", json=post_data)
post_result = response.json()
print(f"\nPOST: {response.status_code}, id: {post_result['id']}")

# 3. PUT request (Full update)
put_data = {
    "id": 1,
    "title": "updated Title",
    "body": "updated post content",
    "userId": 1,
}
put_response = requests.put(f"{BASE_URL}/posts/1", json=put_data)

# 4. PATCH request (Partial update)
patch_data = {"title": "Partially Updated Title"}
patch_response = requests.patch(f"{BASE_URL}/posts/1", json=patch_data)

# 5. DELETE request (Delete post)
delete_response = requests.delete(f"{BASE_URL}/posts/1")

print(
    f"PUT: {put_response.status_code} | "
    f"PATCH: {patch_response.status_code} | "
    f"DELETE: {delete_response.status_code}"
)

# 6. Handling a 404 Not Found error
response = requests.get(f"{BASE_URL}/posts/9999")
if response.status_code == 404:
    print(f"GET /posts/9999 -> {response.status_code} Not found")

# 7. Status code helper function
def explain_status(code):
    messages = {
        200: "OK - Request successful",
        201: "Created - Resource created successfully",
        400: "Bad Request - Invalid Request",
        401: "Unauthorized - Authentication required",
        404: "Not Found - Resource not found",
        500: "Internal Server Error - Server problem",
    }
    return messages.get(code, "Unknown status code")

print("\nStatus code Explanations:")
for code in [200, 201, 400, 401, 404, 500]:
    print(code, "-", explain_status(code))

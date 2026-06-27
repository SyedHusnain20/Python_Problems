# 7. Decorator with Arguments
# Write a decorator called @retry(times=3, delay=1) 
# that retries a function if it fails. Unlike a standard decorator, 
# this one must accept arguments (the number of retries and the delay in seconds between retries).
import time

def retry(times, delay):
    def decor(func):
        def wrapper(*args, **kwargs):
            for attempt in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == times - 1:
                        raise 
                    print(f"Attempt {attempt + 1} failed: {e}. Retrying in {delay}s...")
                    time.sleep(delay)
        return wrapper
    return decor

attempt_counter = 0
@retry(times=5, delay=1)
def unstable_api_call(user_id):
    global attempt_counter
    attempt_counter += 1
    
    if attempt_counter < 5:
        raise ConnectionError("Server is down!")
    
    return f"Success! Data for user {user_id} retrieved."

# Call the function
print("Starting call...")
result = unstable_api_call(42)
print(result)
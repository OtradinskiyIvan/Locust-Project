from locust import HttpUser, task, between


class BasicUser(HttpUser):
    wait_time = between(0.5, 2)

    @task(3)
    def list_items(self):
        self.client.get("/items")

    @task(2)
    def get_item(self):
        self.client.get("/items/1", name="/items/[id]")

    @task(1)
    def health_check(self):
        self.client.get("/health")

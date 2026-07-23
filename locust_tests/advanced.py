from locust import HttpUser, task, SequentialTaskSet, constant
from random import randint


class CreateGetDeleteSequence(SequentialTaskSet):
    created_id = None

    @task
    def create(self):
        resp = self.client.post("/items", json={"name": "load-test-item"})
        if resp.status_code == 201:
            self.created_id = resp.json()["id"]

    @task
    def get_created(self):
        if self.created_id is None:
            return
        self.client.get(f"/items/{self.created_id}", name="/items/[id]")

    @task
    def delete_created(self):
        if self.created_id is None:
            return
        self.client.delete(f"/items/{self.created_id}", name="/items/[id]")
        self.created_id = None
        self.interrupt()


class BrowseItems(SequentialTaskSet):
    @task
    def create(self):
        resp = self.client.post("/items", json={"name": "browse-item"})
        if resp.status_code == 201:
            self.environment.runner.stats.log_request(
                resp.elapsed.total_seconds() * 1000, resp.content
            )

    @task
    def list_then_get_random(self):
        resp = self.client.get("/items")
        if resp.status_code != 200:
            return
        items = resp.json()
        if items:
            idx = randint(0, len(items) - 1)
            self.client.get(f"/items/{items[idx]['id']}", name="/items/[id]")

    @task
    def delete_all(self):
        resp = self.client.get("/items")
        if resp.status_code != 200:
            return
        for item in resp.json():
            self.client.delete(f"/items/{item['id']}", name="/items/[id]")
        self.interrupt()


class AdvancedUser(HttpUser):
    wait_time = constant(1)

    tasks = [CreateGetDeleteSequence, BrowseItems]

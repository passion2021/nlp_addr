from locust import HttpUser, task, between

class ExtractAddrUser(HttpUser):
    wait_time = between(0.5, 2)  # 模拟用户间隔请求时间，可调小进行强压测

    @task
    def extract_addr(self):
        self.client.post(
            "/extract_addr",
            json={
                "text": "改地址周雅旋[3315]  17281409340  陕西省咸阳市杨陵区 陕西省咸阳市杨陵区田园酒店[3315]改成陕西省西安市杨凌农业示范区田园酒店"
            },
            headers={
                "accept": "application/json",
                "Content-Type": "application/json"
            }
        )
# locust -f locustfile.py --host http://120.79.23.19:18000
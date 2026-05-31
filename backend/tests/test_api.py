from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
import pytest
from src.main import app
from src.db import Base, get_db

SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)

TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

@pytest.fixture(scope="function")
def test_db():
    Base.metadata.create_all(bind=engine)
    yield TestingSessionLocal()
    Base.metadata.drop_all(bind=engine)

@pytest.fixture
def client():
    return TestClient(app)

class TestExperimentsAPI:
    def test_root(self, client):
        response = client.get("/")
        assert response.status_code == 200
        assert "name" in response.json()

    def test_health_check(self, client):
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json() == {"status": "healthy"}

    def test_create_experiment(self, client, test_db):
        response = client.post(
            "/api/v1/experiments",
            json={
                "name": "测试实验",
                "owner": "张三",
                "team": "增长团队",
                "description": "这是一个测试实验"
            }
        )
        assert response.status_code == 201
        data = response.json()
        assert data["name"] == "测试实验"
        assert data["owner"] == "张三"

    def test_get_experiments(self, client, test_db):
        client.post(
            "/api/v1/experiments",
            json={
                "name": "测试实验",
                "owner": "张三",
                "team": "增长团队"
            }
        )
        response = client.get("/api/v1/experiments")
        assert response.status_code == 200
        assert isinstance(response.json(), list)

    def test_get_single_experiment(self, client, test_db):
        create_response = client.post(
            "/api/v1/experiments",
            json={
                "name": "测试实验",
                "owner": "张三"
            }
        )
        experiment_id = create_response.json()["id"]

        response = client.get(f"/api/v1/experiments/{experiment_id}")
        assert response.status_code == 200
        assert response.json()["id"] == experiment_id

class TestFreezeOrdersAPI:
    def test_create_freeze_order(self, client, test_db):
        exp_response = client.post(
            "/api/v1/experiments",
            json={
                "name": "测试实验",
                "owner": "张三"
            }
        )
        experiment_id = exp_response.json()["id"]

        response = client.post(
            "/api/v1/freeze-orders",
            json={
                "experiment_id": experiment_id,
                "requested_by": "李四",
                "freeze_reason": "实验完成，申请冻结"
            }
        )
        assert response.status_code == 201
        assert "order_number" in response.json()

class TestCredibilityAPI:
    def test_get_credibility_score(self, client, test_db):
        exp_response = client.post(
            "/api/v1/experiments",
            json={
                "name": "测试实验",
                "owner": "张三"
            }
        )
        experiment_id = exp_response.json()["id"]

        response = client.get(f"/api/v1/credibility/{experiment_id}")
        assert response.status_code == 200
        assert "score" in response.json()
        assert "factors" in response.json()

class TestStatisticsAPI:
    def test_get_statistics(self, client, test_db):
        response = client.get("/api/v1/statistics")
        assert response.status_code == 200
        data = response.json()
        assert "total_experiments" in data
        assert "pending_review" in data
        assert "frozen" in data

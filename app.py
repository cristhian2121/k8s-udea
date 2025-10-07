from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hola desde Flask en EKS"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)

    kubectl create secret docker-registry ecr-secret --dockerserver=$ACCOUNT_ID.dkr.ecr.$REGION.amazonaws.com --docker-username=AWS --docker-password="$(aws ecr get-login-password --region $REGION)"
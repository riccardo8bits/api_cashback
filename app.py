from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/")
def principal():
    dados = {
        "msg":"API esta online",
        "status":"sucesso",


    }
    return jsonify(dados),200

@app.route("/desconto_dinamico", methods=["POST"])
def desconto_dinamico():
    dados_entrada = request.get_json()
    print(dados_entrada)
    valor_original = float(dados_entrada["valor_original"])
    cupom_primeira = dados_entrada["cupom_primeira"]







if __name__ == "__main__":
    app.run(debug=True,port=5002, host='0.0.0.0')

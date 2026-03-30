from flask import Flask, jsonify, request
from flask_pydantic_spec import FlaskPydanticSpec
from datetime import datetime

app = Flask(__name__)

spec = FlaskPydanticSpec('flask', title='First API - SENAI', version='1.0.0')
spec.register(app)


@app.route("/")  # Adicionado o @
def principal():
    dados = {"msg": "API está Online", "status": "sucess"}
    return jsonify(dados), 200


@app.route('/cupomDesconto', methods=['POST'])
def cupomDesconto():  # Adicionado os parâmetros aqui
    try:
        # A lógica agora está indentada dentro da função
        dados_entrada = request.get_json()
        compra = float(dados_entrada['compra'])
        primeira_vez = dados_entrada['primeira_vez']
        cupom = 0
        cupom_especial = 0
        data_processamento = datetime.today().isoformat()

        if compra <= 100:
            cupom = 0
        elif 101 < compra < 500:
            cupom = (compra * 5) / 100
        elif compra >= 500:
            cupom = (compra * 5) / 100
            if primeira_vez.lower() == 'true':  # Tratando a string
                cupom_especial = 25

        total_desconto = cupom + cupom_especial

        dados = {
            "data_processamento": data_processamento,
            "valor_original": compra,
            "total_desconto": total_desconto,
            "valor_final_pagar": compra - total_desconto,
        }
        return jsonify(dados), 200

    except Exception as e:
        return jsonify({"msg": str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True, port=5002, host='0.0.0.0')

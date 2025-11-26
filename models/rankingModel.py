from firebase_admin import db
from datetime import datetime
# from pydantic import BaseModel
# from typing import Optional

referencia = db.reference('/ranking_tribos')

class FirebaseRanking:

    def lerPorSemana(self, numSemana):
        '''
        Vamos pegar os dados nessa função
        '''
        refFilho = referencia.child("semana_" + numSemana)

        return refFilho.get()

    def atualizar(self, idTribo, seSubiu):
        # pega o timestamp no banco de dados
        refTempoQuecomecou = referencia.child("data_comeco") # -> referência para o timestamp
        timestamp = refTempoQuecomecou.get() # -> pega o timestamp

        # converte o timestamp para a data que o python entende
        dataQueComecou = datetime.fromtimestamp(timestamp)
        # pega a data de hoje
        dataDeHoje = datetime.now()

        # calcula a diferença entre as datas
        diferenca = dataDeHoje - dataQueComecou

        # pega o número da semana
        semana = diferenca.days // 7 + 1

        # pega a quantidade de jovens no banco
        refSemanaTribo = referencia.child(f"semana_{semana}/{idTribo}")
        quantidadeDeJovens = refSemanaTribo.get() or 0

        # adiciona ou diminui a quantidade
        if seSubiu:
            quantidadeDeJovens += 1
        else:
            quantidadeDeJovens -= 1

        # atualiza o valor no banco
        refSemanaTribo.set(quantidadeDeJovens)
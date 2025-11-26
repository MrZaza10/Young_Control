from models.rankingModel import FirebaseRanking

modelo = FirebaseRanking()

class RankingController:
    '''
    Controla o que acontece nas requisições
    '''
    
    def lerPorSemana(numSemana):
        '''
        Vai retornar o ranking de determinada semana.
        '''
        dados = modelo.lerPorSemana(numSemana)
        return {"resultado": dados}
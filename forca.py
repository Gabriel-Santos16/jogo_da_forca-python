class Jogo:
    def __init__(self,palavra:str):
        self.palavra = list(palavra)
        self.ntentativas = 6
        self.tentativas = list()
        self.rascunho = [" " for i in range(len(self.palavra))]
        self.vencido = False
    def tentar(self,letra:str):
        if not self.terminar_jogo():
            if len(letra)==1 and not letra in self.tentativas:
                if letra in self.palavra:            
                    for i,l in enumerate(self.palavra):
                        if letra==l:
                            self.rascunho[i] = letra
                else:
                    self.ntentativas -= 1
                self.tentativas.append(letra)
    def terminar_jogo(self) -> bool:
        if self.ntentativas<1:
            return True
        elif self.rascunho==self.palavra:
            self.vencido = True
            return True
        else:
            return False
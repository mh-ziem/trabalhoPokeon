class MaquinaPokemon:
    TIPOS_VALIDOS = {"Te", "Fa", "Ag", "El", "Ps", "Fo", "Vo", "Gr", "Dr"}

    def __init__(self, cadeia: str):
        self.cadeia_bruta = cadeia
        self.elementos = []

    def validar_sintaxe(self) -> bool:
        if not self._entrada_e_string():
            return False

        cadeia = self._normalizar_cadeia()

        if not self._cadeia_nao_esta_vazia(cadeia):
            return False

        partes = self._separar_elementos(cadeia)

        if not self._nao_existem_partes_vazias(partes):
            return False

        if not self._todos_os_tokens_sao_validos(partes):
            return False

        self.elementos = self._limpar_tokens(partes)
        return True

    def validar_transicoes(self) -> bool:
        if not self._existe_lista_de_elementos():
            return False

        if self._cadeia_tem_um_ou_zero_elementos():
            return True

        for indice in range(len(self.elementos) - 1):
            atual = self._obter_token_atual(indice)
            proximo = self._obter_proximo_token(indice)

            if not self._transicao_e_valida(atual, proximo):
                return False

        return True

    def _entrada_e_string(self) -> bool:
        return isinstance(self.cadeia_bruta, str)

    def _normalizar_cadeia(self) -> str:
        return self.cadeia_bruta.strip()

    def _cadeia_nao_esta_vazia(self, cadeia: str) -> bool:
        return cadeia != ""

    def _separar_elementos(self, cadeia: str) -> list:
        return cadeia.split("|")

    def _nao_existem_partes_vazias(self, partes: list) -> bool:
        for parte in partes:
            if parte.strip() == "":
                return False
        return True

    def _todos_os_tokens_sao_validos(self, partes: list) -> bool:
        for parte in partes:
            token = parte.strip()
            if token not in self.TIPOS_VALIDOS:
                return False
        return True

    def _limpar_tokens(self, partes: list) -> list:
        tokens_limpos = []

        for parte in partes:
            tokens_limpos.append(parte.strip())

        return tokens_limpos

    def _existe_lista_de_elementos(self) -> bool:
        return isinstance(self.elementos, list) and len(self.elementos) > 0

    def _cadeia_tem_um_ou_zero_elementos(self) -> bool:
        return len(self.elementos) <= 1

    def _obter_token_atual(self, indice: int) -> str:
        return self.elementos[indice]

    def _obter_proximo_token(self, indice: int) -> str:
        return self.elementos[indice + 1]

    def _transicao_e_valida(self, atual: str, proximo: str) -> bool:
        if self._agua_nao_pode_ir_para_eletrico(atual, proximo):
            return False

        if self._eletrico_nao_pode_ir_para_agua(atual, proximo):
            return False

        if self._voador_so_pode_ir_para_dragao(atual, proximo):
            return False

        if self._fogo_so_pode_ir_para_dragao_ou_voador(atual, proximo):
            return False

        if self._fantasma_nao_pode_ir_para_psiquico(atual, proximo):
            return False

        return True

    def _agua_nao_pode_ir_para_eletrico(self, atual: str, proximo: str) -> bool:
        return atual == "Ag" and proximo == "El"

    def _eletrico_nao_pode_ir_para_agua(self, atual: str, proximo: str) -> bool:
        return atual == "El" and proximo == "Ag"

    def _voador_so_pode_ir_para_dragao(self, atual: str, proximo: str) -> bool:
        return atual == "Vo" and proximo != "Dr"

    def _fogo_so_pode_ir_para_dragao_ou_voador(self, atual: str, proximo: str) -> bool:
        return atual == "Fo" and proximo not in {"Dr", "Vo"}

    def _fantasma_nao_pode_ir_para_psiquico(self, atual: str, proximo: str) -> bool:
        return atual == "Fa" and proximo == "Ps"
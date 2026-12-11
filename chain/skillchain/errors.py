"""Runner hazırlık hatası (§5.3). runner ve adapters modülleri ortak kullanır."""


class RunnerError(Exception):
    def __init__(self, code):
        super().__init__(code)
        self.code = code

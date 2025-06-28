class LivreIndisponnibleError(Exception):
        def __init__(self,message="Ce livre est indisponnible"):
            super().__init__(message)

class MembreInexistantError(Exception):
        def __init__(self,message="Ce membre est inexistant"):
            super().__init__(message)

class LivreInexistantError(Exception):
        def __init__(self,message="Livre inexistant"):
              super().__init__(message)

class QuotaEmpruntDepasseError(Exception):
      def __init__(self,message="Vous avez dépassé la limite d'empruntes"):
            super().__init__(message)
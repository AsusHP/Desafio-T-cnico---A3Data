import logging
import sys
import os

def setup_logging() -> None:
    """Configuração centralizada de logging para a aplicação"""

    log_format = "%(asctime)s [%(levelname)s] %(name)s: %(message)s"
    
    logging.basicConfig(
        format=log_format,
        level=logging.INFO,
        handlers=[
            logging.StreamHandler(sys.stdout)
        ],
        force=True
    )
    

def get_logger(name: str) -> logging.Logger:
    """Retorna um logger configurado para o módulo específico para ser utilizado durante o sistema"""
    return logging.getLogger(name)
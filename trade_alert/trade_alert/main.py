from logger import Logger
from executor import Executor

if __name__ == "__main__":
    logg = Logger()
    logg.setup_logger()
    logg.logging('Execution started...')
    
    ex = Executor()
    ex.server_starten()

    logg.logging('Execution ended...')

import logging

class Logger:
    instance = None 

    def __new__(cls):
        if cls.instance is None:
            cls.instance = super().__new__(cls)
        return cls.instance
   
    def setup_logger(self):
        logging.basicConfig(
            #filename='app.log',
            #filemode='w',
            level=logging.DEBUG,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            encoding='utf-8'
        )
    
    def logging(self, object: str):
        
        try:
            logging.debug('The value of the object is: ' + object)
            logging.debug('no Error')
        except Exception as e:
           
            logging.debug(f"Error: {e}")

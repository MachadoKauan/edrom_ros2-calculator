import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts

class Servidor(Node):
    def __init__(self):
        super().__init__('servidor_calculadora')
        
        self.servico = self.create_service(
            AddTwoInts,
            'add_two_ints',
            self.callback_soma)
            
        self.get_logger().info('Servidor no ar, esperando valores...')

    def callback_soma(self, pedido, resposta):
        num1 = pedido.a
        num2 = pedido.b
        resposta.sum = num1 + num2
        return resposta

def main(args=None):
    rclpy.init(args=args)
    servidor = Servidor()
    rclpy.spin(servidor)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
import sys
import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts

class Cliente(Node):
    def __init__(self):
        super().__init__('cliente_calculadora')
        
        self.cliente = self.create_client(AddTwoInts, 'add_two_ints')
        
        while not self.cliente.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Servidor não está no ar, esperando...')
        
        self.pedido = AddTwoInts.Request()

    def enviar_pedido(self, a, b):
        self.pedido.a = a
        self.pedido.b = b
        
        self.futuro = self.cliente.call_async(self.pedido)
        return self.futuro

def main(args=None):
    rclpy.init(args=args)

    if len(sys.argv) != 3:
        print('Para usar digite: ros2 run calculator cliente NUMERO1 NUMERO2')
        return

    cliente = Cliente()
    
    num1 = int(sys.argv[1])
    num2 = int(sys.argv[2])
    futuro = cliente.enviar_pedido(num1, num2)
    
    rclpy.spin_until_future_complete(cliente, futuro)
    
    if futuro.result() is not None:
        resposta = futuro.result()
        cliente.get_logger().info(f'A soma é: {resposta.sum}')
    else:
        cliente.get_logger().error('O serviço falhou :(')

    cliente.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
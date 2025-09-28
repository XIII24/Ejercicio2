import unittest
from Calculadora import Calculadora

class TestCalculadora(unittest.TestCase):

    def setUp(self):
        
        self.calc = Calculadora()

    #Suma
    def test_suma_basica(self):
        self.assertEqual(self.calc.Suma(2, 3), 5)

    def test_suma_con_cero(self):
        self.assertEqual(self.calc.Suma(0, 10), 10)

    def test_suma_tipo_invalido(self):
        with self.assertRaises(TypeError):
            self.calc.Suma("hola", 5)

    #Resta
    def test_resta_basica(self):
        self.assertEqual(self.calc.Resta(10, 4), 6)

    def test_resta_negativos(self):
        self.assertEqual(self.calc.Resta(-5, -3), -2)

    def test_resta_tipo_invalido(self):
        with self.assertRaises(TypeError):
            self.calc.Resta(10, "x")

    #Producto
    def test_producto_basico(self):
        self.assertEqual(self.calc.Producto(3, 4), 12)

    def test_producto_por_cero(self):
        self.assertEqual(self.calc.Producto(100, 0), 0)

    def test_producto_tipo_invalido(self):
        with self.assertRaises(TypeError):
            self.calc.Producto("a", 3)

    #División
    def test_division_basica(self):
        self.assertEqual(self.calc.Division(10, 2), 5)

    def test_division_por_cero(self):
        with self.assertRaises(ValueError):
            self.calc.Division(10, 0)

    def test_division_tipo_invalido(self):
        with self.assertRaises(TypeError):
            self.calc.Division("x", 5)

    #Potencia de 2
    def test_potencia2_basica(self):
        self.assertEqual(self.calc.Potencia_2(4), 16)

    def test_potencia2_cero(self):
        self.assertEqual(self.calc.Potencia_2(0), 0)

    def test_potencia2_tipo_invalido(self):
        with self.assertRaises(TypeError):
            self.calc.Potencia_2("dato")

    #Potencia de n
    def test_potencia_basica(self):
        self.assertEqual(self.calc.Potencia_n(2, 3), 8)

    def test_potencia_con_negativo(self):
        self.assertEqual(self.calc.Potencia_n(2, -2), 0.25)

    def test_potencia_tipo_invalido(self):
        with self.assertRaises(TypeError):
            self.calc.Potencia_n(2, "exp")

    #Raíz cuadrada
    def test_raiz_cuadrada_basica(self):
        self.assertEqual(self.calc.Raiz_cuadrada(16), 4)

    def test_raiz_cuadrada_cero(self):
        self.assertEqual(self.calc.Raiz_cuadrada(0), 0)

    def test_raiz_cuadrada_negativo(self):
        with self.assertRaises(ValueError):
            self.calc.Raiz_cuadrada(-9)


if __name__ == "__main__":
    unittest.main()

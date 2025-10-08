class Toppings:
	def __init__(self, topping_type, weight):
		self.__topping_type = topping_type
		self.__weight = weight
	def get_topping_type(self):
		return self.__topping_type
	def set_topping_type(self):
		return set_topping_type
	def get_weight(self):
		return self.weight
	def set_weight(self):
		return self.weight
class Dough:
	def __init__(self, flour_type, baking_technique, weight):
		self.__flour_type = flour_type
		self.__baking_technique = baking_technique
		self.__weight = weight
	def get_flour_type(self):
		return self.__flour_type
	def set_flour_type(self):
		return self.__flour_type
	def get_baking_technique(self):
		return self.__baking_technique
	def set_baking_technique(self):
		return self.__baking_technique
	def get_weight(self):
		return self.weight
	def set_weight(self):
		return self.weight
class Pizza:
	def __init__(self, name, dough, toppings_capacity):
		self.__name = name
		self.__dough = dough
		self.__toppings_capacity = toppings_capacity
		self.toppings = {}
	def get_name(self):
		return self.__name
	def set_name(self):
		return self.__name
	def get_dough(self):
		return self.__dough
	def set_dough(self):
		return self.__dough
	def get_toppings_capacity(self):
		return self.__toppings_capacity
	def set_toppings_capacity(self):
		return self.__toppings_capacity
	def get_toppings(self):
		return self.__toppings 
	def set_toppings(self):
		return self.__toppings
	def add_topping(self, topping):
		if topping.type not in self.__toppings:
			if len(self.__toppings) >= self.__toppings_capacity:
				raise ValueError("Not enough space for another topping")
			self.__toppings[topping.type] = topping.weight
		else:
			self.__toppings[topping.type] += topping.weight 
	def calculate_total_weight(self):
		return self.__dough.weight + sum(self.__toppings.values())

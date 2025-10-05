class Rectangle:
    # Metoda inicjalizująca obiekt
    def __init__(self, width, height):
        # Inicjalizacja "prywatnych" atrybutów.
        # Konwencja z podkreśleniem (_) sugeruje, że te atrybuty powinny być
        # modyfikowane tylko za pośrednictwem property setterów.
        self._width = 0
        self._height = 0
        
        # Użycie setterów 'width' i 'height' do ustawienia wartości.
        # Zapewnia to, że walidacja (np. sprawdzenie, czy wartość jest dodatnia)
        # zostanie uruchomiona natychmiast po utworzeniu obiektu.
        self.width = width  
        self.height = height 
    
    # --- Właściwość WIDTH (Szerokość) ---
    
    # Getter: Odpowiada za odczyt wartości (np. rect.width)
    @property
    def width(self):
        # Zwraca wewnętrznie przechowywaną wartość
        return self._width
    
    # Setter: Odpowiada za ustawienie wartości i walidację (np. rect.width = 10)
    @width.setter
    def width(self, value):
        # Walidacja: upewnienie się, że szerokość jest dodatnia
        if value <= 0:
            raise ValueError("Width must be positive")
        # Zapisz wartość w wewnętrznym atrybucie
        self._width = value
    
    # --- Właściwość HEIGHT (Wysokość) ---
    
    # Getter: Odpowiada za odczyt wartości (np. rect.height)
    @property
    def height(self):
        return self._height
    
    # Setter: Odpowiada za ustawienie wartości i walidację (np. rect.height = 5)
    @height.setter
    def height(self, value):
        # Walidacja: upewnienie się, że wysokość jest dodatnia
        if value <= 0:
            raise ValueError("Height must be positive")
        # Zapisz wartość w wewnętrznym atrybucie
        self._height = value
    
    # --- Właściwości Wyliczeniowe (Tylko do odczytu) ---
    
    # Właściwość "Area" (Powierzchnia) - obliczana dynamicznie
    @property
    def area(self):
        # Użycie self.width i self.height (wywoła ich gettery) do obliczeń
        return self.width * self.height
    
    # Właściwość "Perimeter" (Obwód) - obliczana dynamicznie
    @property
    def perimeter(self):
        # Użycie self.width i self.height (wywoła ich gettery) do obliczeń
        return 2 * (self.width + self.height)
    
    # --- Właściwość DIMENSIONS (Wymiary) ---
    
    # Getter: Zwraca wymiary jako krotkę (np. rect.dimensions)
    @property
    def dimensions(self):
        # Zwraca krotkę, używając getterów width i height
        return (self.width, self.height)
    
    # Setter: Przyjmuje krotkę i ustawia obie wartości naraz
    @dimensions.setter
    def dimensions(self, dimensions):
        # Rozpakowanie krotki bezpośrednio na width i height
        # To wywoła settery @width.setter i @height.setter, 
        # automatycznie uruchamiając walidację dla obu wartości.
        self.width, self.height = dimensions
    
    # Deleter: Resetuje stan właściwości (np. del rect.dimensions)
    @dimensions.deleter
    def dimensions(self):
        # Resetowanie szerokości i wysokości do wartości 1.
        # Użycie self.width = 1 i self.height = 1 zapewnia, że 
        # @width.setter i @height.setter uruchomią się, wykonując walidację.
        self.width = 1
        self.height = 1
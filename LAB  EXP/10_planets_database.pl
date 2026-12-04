% Prolog database for planets.

planet(mercury, terrestrial).
planet(venus, terrestrial).
planet(earth, terrestrial).
planet(mars, terrestrial).
planet(jupiter, gas_giant).
planet(saturn, gas_giant).
planet(uranus, ice_giant).
planet(neptune, ice_giant).

% Example queries:
% ?- planet(earth, Type).
% ?- planet(Name, gas_giant).

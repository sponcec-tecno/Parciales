#include <array>
#include <iostream>

const int N = 200;

int main(){

	double ti = 0.0;
	double tf = 5.0;

	//condiciones iniciales
	double x0 = 0.0;
	double v0 = 2.0;

	//alisto arrays
	std::array<double, N> x;
	std::array<double, N> v;

	//soluciono con Euler
	x[0] = x0;
	v[0] = v0;
	double h = (tf-ti)/(N-1);
	double n {};

	for(int i = 1; i < N; ++i){
		x[i] = x[i-1]+(h*v[i-1]);
		v[i] = v[i-1]+(h*(-4*v[i-1]-5*x[i-1]));
		if(x[i]<0.0) {
			std::cout << h*i << "," << 0.0 << "\n";
			n = i;
			break;
		}
	}

	for(int i = 0; i < n; ++i){

		std::cout << h*i << "," << x[i] << "\n";

	}

	return 0;
}


set boxwidth  0.3
set key outside horizontal bottom right title "" font "arial bold, 16" textcolor rgb"black"
set offset graph 0.0, graph 0.1, graph 0.1, graph 0.1

set xrange [0.95:]
set style function lines 
set pointsize 2
set style fill empty border -1
set xzeroaxis lt 6 lc rgb "grey" lw 3
set terminal unknown
f(x) = a*x**b
b = 1
a = 10000
fit f(x) 'pan_genome.txt' using 1:2 via a, b
plot 'pan_genome.txt' using 1:2 with dots notitle ,\
f(x) lc rgb "orange"  lw 4 title sprintf('Power-fit Curve Equation: f(x) = %.2f·x^{%.2f}', a, b)  

f1(x) = c*exp(d*x)
d = -1
c = 10000
fit f1(x) 'core_genome.txt' using 1:2 via c, d
replot 'core_genome.txt' using 1:2 with dots notitle ,\
f1(x) lc rgb"purple"  lw 4 title sprintf('Exponential Curve Equation:   f1(x) = %.2f·e^{%.2f.x}', c, d ) 

replot "pan_genome.txt" using 1:2 with points ps 0.3 pt 7 lc rgb"cyan"  title '                                               Total gene families'  

unset output
set terminal pdf enhanced size 8,6
set title "\nCore-Pan Plot\n" font "arial bold, 20" textcolor rgb"blue"
set xlabel "\nNumber of Genomes\n" font "arial bold, 18" textcolor rgb"black"
set ylabel "\nNumber of Gene Families\n" font "arial bold, 18" textcolor rgb"black"
set xtics  font "arial bold, 16" textcolor rgb"black"
set ytics 500 font "arial bold, 16" textcolor rgb"black"
set output 'Core_Pan_Dot_Plot.pdf'

replot "core_genome.txt" using 1:2 with points ps 0.3 pt 7 lc rgb"pink" title '                                               Core gene families'
unset output
exit gnuplot;



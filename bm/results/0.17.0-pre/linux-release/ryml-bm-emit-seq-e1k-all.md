## emit benchmark: seq-e1k

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-seq-e1k-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-seq-e1k-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: seq-e1k

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-seq-e1k-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-seq-e1k-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-e1k: MB/s](./ryml-bm-emit-seq-e1k-all-mega_bytes_per_second.png)](./ryml-bm-emit-seq-e1k-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-e1k: CPU time](./ryml-bm-emit-seq-e1k-all-cpu_time_ms.png)](./ryml-bm-emit-seq-e1k-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------+
|                                           emit benchmark: seq-e1k                                            |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       | 1790.09 | 225.97x | 22496.81% |          0.46 |       0.00x |     -99.56% |
| ryml_yaml_ievt_str               | 2040.79 | 257.62x | 25661.50% |          0.40 |       0.00x |     -99.61% |
| ryml_yaml_ievt_ostream           | 2276.05 | 287.31x | 28631.31% |          0.36 |       0.00x |     -99.65% |
| ryml_yaml_ievt_ofstream          | 1989.02 | 251.08x | 25008.06% |          0.41 |       0.00x |     -99.60% |
| ryml_yaml_ievt_file              | 1581.82 | 199.68x | 19867.77% |          0.52 |       0.01x |     -99.50% |
| ryml_yaml_ievt_str_file          | 1707.03 | 215.48x | 21448.37% |          0.48 |       0.00x |     -99.54% |
| ryml_yaml_tree_str_reserve       | 2364.47 | 298.47x | 29747.48% |          0.35 |       0.00x |     -99.66% |
| ryml_yaml_tree_str               | 2588.68 | 326.78x | 32577.76% |          0.32 |       0.00x |     -99.69% |
| ryml_yaml_tree_ostream           | 2200.41 | 277.76x | 27676.40% |          0.37 |       0.00x |     -99.64% |
| ryml_yaml_tree_ofstream          | 1946.29 | 245.69x | 24468.60% |          0.42 |       0.00x |     -99.59% |
| ryml_yaml_tree_file              | 1936.91 | 244.50x | 24350.18% |          0.42 |       0.00x |     -99.59% |
| ryml_yaml_tree_str_file          | 2257.01 | 284.91x | 28390.93% |          0.36 |       0.00x |     -99.65% |
| ryml_yaml_ievt_nosty_str_reserve | 1773.47 | 223.87x | 22287.01% |          0.46 |       0.00x |     -99.55% |
| ryml_yaml_ievt_nosty_str         |  686.36 |  86.64x |  8564.11% |          1.20 |       0.01x |     -98.85% |
| ryml_yaml_ievt_nosty_ostream     |  713.60 |  90.08x |  8908.01% |          1.15 |       0.01x |     -98.89% |
| ryml_yaml_ievt_nosty_ofstream    |  682.91 |  86.21x |  8520.61% |          1.20 |       0.01x |     -98.84% |
| ryml_yaml_ievt_nosty_file        |  624.72 |  78.86x |  7786.10% |          1.32 |       0.01x |     -98.73% |
| ryml_yaml_ievt_nosty_str_file    |  657.28 |  82.97x |  8197.07% |          1.25 |       0.01x |     -98.79% |
| ryml_yaml_tree_nosty_str_reserve | 2456.85 | 310.14x | 30913.58% |          0.33 |       0.00x |     -99.68% |
| ryml_yaml_tree_nosty_str         |  750.28 |  94.71x |  9371.08% |          1.10 |       0.01x |     -98.94% |
| ryml_yaml_tree_nosty_ostream     |  718.06 |  90.64x |  8964.29% |          1.14 |       0.01x |     -98.90% |
| ryml_yaml_tree_nosty_ofstream    |  683.93 |  86.33x |  8533.44% |          1.20 |       0.01x |     -98.84% |
| ryml_yaml_tree_nosty_file        |  683.78 |  86.32x |  8531.56% |          1.20 |       0.01x |     -98.84% |
| ryml_yaml_tree_nosty_str_file    |  717.90 |  90.62x |  8962.33% |          1.14 |       0.01x |     -98.90% |
| fyaml_str_reserve                |   45.48 |   5.74x |   474.14% |         18.06 |       0.17x |     -82.58% |
| fyaml_str                        |   45.52 |   5.75x |   474.61% |         18.05 |       0.17x |     -82.60% |
| fyaml_ostream                    |   45.19 |   5.70x |   470.46% |         18.18 |       0.18x |     -82.47% |
| yamlcpp_                         |    7.92 |   1.00x |     0.00% |        103.71 |       1.00x |       0.00% |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
```


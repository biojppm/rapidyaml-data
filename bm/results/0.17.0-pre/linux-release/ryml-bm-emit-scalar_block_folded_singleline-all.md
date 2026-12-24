## emit benchmark: scalar_block_folded_singleline

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-scalar_block_folded_singleline-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-scalar_block_folded_singleline-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: scalar_block_folded_singleline

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-scalar_block_folded_singleline-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-scalar_block_folded_singleline-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-scalar_block_folded_singleline: MB/s](./ryml-bm-emit-scalar_block_folded_singleline-all-mega_bytes_per_second.png)](./ryml-bm-emit-scalar_block_folded_singleline-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-scalar_block_folded_singleline: CPU time](./ryml-bm-emit-scalar_block_folded_singleline-all-cpu_time_ms.png)](./ryml-bm-emit-scalar_block_folded_singleline-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------+
|                                emit benchmark: scalar_block_folded_singleline                                |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       | 1075.75 | 128.35x | 12735.48% |          0.00 |       0.01x |     -99.22% |
| ryml_yaml_ievt_str               | 1098.60 | 131.08x | 13008.19% |          0.00 |       0.01x |     -99.24% |
| ryml_yaml_ievt_ostream           |  625.78 |  74.67x |  7366.55% |          0.01 |       0.01x |     -98.66% |
| ryml_yaml_ievt_ofstream          |  537.83 |  64.17x |  6317.23% |          0.01 |       0.02x |     -98.44% |
| ryml_yaml_ievt_file              |  619.96 |  73.97x |  7297.14% |          0.01 |       0.01x |     -98.65% |
| ryml_yaml_ievt_str_file          |  919.42 | 109.70x | 10870.20% |          0.01 |       0.01x |     -99.09% |
| ryml_yaml_tree_str_reserve       | 1184.83 | 141.37x | 14037.01% |          0.00 |       0.01x |     -99.29% |
| ryml_yaml_tree_str               | 1187.37 | 141.67x | 14067.27% |          0.00 |       0.01x |     -99.29% |
| ryml_yaml_tree_ostream           |  650.06 |  77.56x |  7656.32% |          0.01 |       0.01x |     -98.71% |
| ryml_yaml_tree_ofstream          |  538.58 |  64.26x |  6326.18% |          0.01 |       0.02x |     -98.44% |
| ryml_yaml_tree_file              |  688.20 |  82.11x |  8111.41% |          0.01 |       0.01x |     -98.78% |
| ryml_yaml_tree_str_file          |  980.21 | 116.96x | 11595.54% |          0.01 |       0.01x |     -99.14% |
| ryml_yaml_ievt_nosty_str_reserve | 1074.92 | 128.26x | 12725.54% |          0.00 |       0.01x |     -99.22% |
| ryml_yaml_ievt_nosty_str         |  519.91 |  62.03x |  6103.44% |          0.01 |       0.02x |     -98.39% |
| ryml_yaml_ievt_nosty_ostream     |  342.43 |  40.86x |  3985.80% |          0.02 |       0.02x |     -97.55% |
| ryml_yaml_ievt_nosty_ofstream    |  323.28 |  38.57x |  3757.27% |          0.02 |       0.03x |     -97.41% |
| ryml_yaml_ievt_nosty_file        |  357.50 |  42.66x |  4165.60% |          0.01 |       0.02x |     -97.66% |
| ryml_yaml_ievt_nosty_str_file    |  471.71 |  56.28x |  5528.28% |          0.01 |       0.02x |     -98.22% |
| ryml_yaml_tree_nosty_str_reserve | 1175.37 | 140.24x | 13924.11% |          0.00 |       0.01x |     -99.29% |
| ryml_yaml_tree_nosty_str         |  505.62 |  60.33x |  5932.92% |          0.01 |       0.02x |     -98.34% |
| ryml_yaml_tree_nosty_ostream     |  384.15 |  45.84x |  4483.60% |          0.01 |       0.02x |     -97.82% |
| ryml_yaml_tree_nosty_ofstream    |  359.54 |  42.90x |  4189.96% |          0.01 |       0.02x |     -97.67% |
| ryml_yaml_tree_nosty_file        |  379.77 |  45.31x |  4431.30% |          0.01 |       0.02x |     -97.79% |
| ryml_yaml_tree_nosty_str_file    |  462.49 |  55.18x |  5418.31% |          0.01 |       0.02x |     -98.19% |
| fyaml_str_reserve                |   47.67 |   5.69x |   468.73% |          0.11 |       0.18x |     -82.42% |
| fyaml_str                        |   47.72 |   5.69x |   469.42% |          0.11 |       0.18x |     -82.44% |
| fyaml_ostream                    |   46.48 |   5.55x |   454.58% |          0.11 |       0.18x |     -81.97% |
| yamlcpp_                         |    8.38 |   1.00x |     0.00% |          0.63 |       1.00x |       0.00% |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
```


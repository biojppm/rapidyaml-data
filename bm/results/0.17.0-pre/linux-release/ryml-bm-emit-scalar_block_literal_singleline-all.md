## emit benchmark: scalar_block_literal_singleline

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-scalar_block_literal_singleline-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-scalar_block_literal_singleline-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: scalar_block_literal_singleline

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-scalar_block_literal_singleline-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-scalar_block_literal_singleline-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-scalar_block_literal_singleline: MB/s](./ryml-bm-emit-scalar_block_literal_singleline-all-mega_bytes_per_second.png)](./ryml-bm-emit-scalar_block_literal_singleline-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-scalar_block_literal_singleline: CPU time](./ryml-bm-emit-scalar_block_literal_singleline-all-cpu_time_ms.png)](./ryml-bm-emit-scalar_block_literal_singleline-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------+
|                               emit benchmark: scalar_block_literal_singleline                                |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  933.37 | 111.24x | 11023.59% |          0.01 |       0.01x |     -99.10% |
| ryml_yaml_ievt_str               |  953.79 | 113.67x | 11266.99% |          0.01 |       0.01x |     -99.12% |
| ryml_yaml_ievt_ostream           |  642.45 |  76.57x |  7556.51% |          0.01 |       0.01x |     -98.69% |
| ryml_yaml_ievt_ofstream          |  569.99 |  67.93x |  6692.92% |          0.01 |       0.01x |     -98.53% |
| ryml_yaml_ievt_file              |  680.92 |  81.15x |  8014.99% |          0.01 |       0.01x |     -98.77% |
| ryml_yaml_ievt_str_file          |  815.26 |  97.16x |  9615.97% |          0.01 |       0.01x |     -98.97% |
| ryml_yaml_tree_str_reserve       | 1008.27 | 120.16x | 11916.27% |          0.01 |       0.01x |     -99.17% |
| ryml_yaml_tree_str               | 1011.71 | 120.57x | 11957.22% |          0.01 |       0.01x |     -99.17% |
| ryml_yaml_tree_ostream           |  658.36 |  78.46x |  7746.14% |          0.01 |       0.01x |     -98.73% |
| ryml_yaml_tree_ofstream          |  592.75 |  70.64x |  6964.16% |          0.01 |       0.01x |     -98.58% |
| ryml_yaml_tree_file              |  715.66 |  85.29x |  8429.03% |          0.01 |       0.01x |     -98.83% |
| ryml_yaml_tree_str_file          |  851.04 | 101.42x | 10042.40% |          0.01 |       0.01x |     -99.01% |
| ryml_yaml_ievt_nosty_str_reserve |  936.64 | 111.63x | 11062.57% |          0.01 |       0.01x |     -99.10% |
| ryml_yaml_ievt_nosty_str         |  516.10 |  61.51x |  6050.77% |          0.01 |       0.02x |     -98.37% |
| ryml_yaml_ievt_nosty_ostream     |  343.59 |  40.95x |  3994.76% |          0.02 |       0.02x |     -97.56% |
| ryml_yaml_ievt_nosty_ofstream    |  321.49 |  38.31x |  3731.41% |          0.02 |       0.03x |     -97.39% |
| ryml_yaml_ievt_nosty_file        |  358.73 |  42.75x |  4175.19% |          0.01 |       0.02x |     -97.66% |
| ryml_yaml_ievt_nosty_str_file    |  471.19 |  56.15x |  5515.45% |          0.01 |       0.02x |     -98.22% |
| ryml_yaml_tree_nosty_str_reserve | 1010.54 | 120.43x | 11943.28% |          0.01 |       0.01x |     -99.17% |
| ryml_yaml_tree_nosty_str         |  506.34 |  60.34x |  5934.40% |          0.01 |       0.02x |     -98.34% |
| ryml_yaml_tree_nosty_ostream     |  384.55 |  45.83x |  4482.99% |          0.01 |       0.02x |     -97.82% |
| ryml_yaml_tree_nosty_ofstream    |  360.45 |  42.96x |  4195.69% |          0.01 |       0.02x |     -97.67% |
| ryml_yaml_tree_nosty_file        |  378.84 |  45.15x |  4414.88% |          0.01 |       0.02x |     -97.79% |
| ryml_yaml_tree_nosty_str_file    |  463.95 |  55.29x |  5429.26% |          0.01 |       0.02x |     -98.19% |
| fyaml_str_reserve                |   51.02 |   6.08x |   508.09% |          0.10 |       0.16x |     -83.56% |
| fyaml_str                        |   51.06 |   6.09x |   508.54% |          0.10 |       0.16x |     -83.57% |
| fyaml_ostream                    |   49.59 |   5.91x |   490.97% |          0.11 |       0.17x |     -83.08% |
| yamlcpp_                         |    8.39 |   1.00x |     0.00% |          0.63 |       1.00x |       0.00% |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
```


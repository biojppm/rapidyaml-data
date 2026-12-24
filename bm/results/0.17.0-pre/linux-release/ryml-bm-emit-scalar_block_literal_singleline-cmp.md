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
  * [MB/s](./ryml-bm-emit-scalar_block_literal_singleline-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-scalar_block_literal_singleline-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-scalar_block_literal_singleline: MB/s](./ryml-bm-emit-scalar_block_literal_singleline-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-scalar_block_literal_singleline-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-scalar_block_literal_singleline: CPU time](./ryml-bm-emit-scalar_block_literal_singleline-cmp-cpu_time_ms.png)](./ryml-bm-emit-scalar_block_literal_singleline-cmp-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------+
|                        emit benchmark: scalar_block_literal_singleline                        |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml.ievt         |  933.37 | 111.24x | 11023.59% |          0.01 |       0.01x |     -99.10% |
| ryml.tree         | 1008.27 | 120.16x | 11916.27% |          0.01 |       0.01x |     -99.17% |
| fyaml_str_reserve |   51.02 |   6.08x |   508.09% |          0.10 |       0.16x |     -83.56% |
| fyaml_str         |   51.06 |   6.09x |   508.54% |          0.10 |       0.16x |     -83.57% |
| fyaml_ostream     |   49.59 |   5.91x |   490.97% |          0.11 |       0.17x |     -83.08% |
| yamlcpp_          |    8.39 |   1.00x |     0.00% |          0.63 |       1.00x |       0.00% |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
```


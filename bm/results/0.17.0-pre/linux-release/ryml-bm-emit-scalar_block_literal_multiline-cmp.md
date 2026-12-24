## emit benchmark: scalar_block_literal_multiline

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-scalar_block_literal_multiline-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-scalar_block_literal_multiline-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: scalar_block_literal_multiline

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-scalar_block_literal_multiline-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-scalar_block_literal_multiline-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-scalar_block_literal_multiline: MB/s](./ryml-bm-emit-scalar_block_literal_multiline-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-scalar_block_literal_multiline-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-scalar_block_literal_multiline: CPU time](./ryml-bm-emit-scalar_block_literal_multiline-cmp-cpu_time_ms.png)](./ryml-bm-emit-scalar_block_literal_multiline-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                        emit benchmark: scalar_block_literal_multiline                        |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         | 1514.44 |  48.17x | 4717.47% |          0.05 |       0.02x |     -97.92% |
| ryml.tree         | 1591.96 |  50.64x | 4964.08% |          0.05 |       0.02x |     -98.03% |
| fyaml_str_reserve |   53.48 |   1.70x |   70.14% |          1.36 |       0.59x |     -41.22% |
| fyaml_str         |   53.65 |   1.71x |   70.67% |          1.35 |       0.59x |     -41.41% |
| fyaml_ostream     |   53.07 |   1.69x |   68.81% |          1.37 |       0.59x |     -40.76% |
| yamlcpp_          |   31.44 |   1.00x |    0.00% |          2.31 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```


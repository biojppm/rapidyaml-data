## emit benchmark: scalar_block_folded_multiline

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-scalar_block_folded_multiline-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-scalar_block_folded_multiline-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: scalar_block_folded_multiline

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-scalar_block_folded_multiline-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-scalar_block_folded_multiline-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-scalar_block_folded_multiline: MB/s](./ryml-bm-emit-scalar_block_folded_multiline-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-scalar_block_folded_multiline-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-scalar_block_folded_multiline: CPU time](./ryml-bm-emit-scalar_block_folded_multiline-cmp-cpu_time_ms.png)](./ryml-bm-emit-scalar_block_folded_multiline-cmp-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------+
|                         emit benchmark: scalar_block_folded_multiline                         |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml.ievt         | 2418.32 | 299.98x | 29897.53% |          0.03 |       0.00x |     -99.67% |
| ryml.tree         | 2602.47 | 322.82x | 32181.66% |          0.03 |       0.00x |     -99.69% |
| fyaml_str_reserve |   52.18 |   6.47x |   547.32% |          1.39 |       0.15x |     -84.55% |
| fyaml_str         |   52.27 |   6.48x |   548.40% |          1.39 |       0.15x |     -84.58% |
| fyaml_ostream     |   52.05 |   6.46x |   545.60% |          1.39 |       0.15x |     -84.51% |
| yamlcpp_          |    8.06 |   1.00x |     0.00% |          9.00 |       1.00x |       0.00% |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
```


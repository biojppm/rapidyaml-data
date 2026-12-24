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
  * [MB/s](./ryml-bm-emit-scalar_block_folded_singleline-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-scalar_block_folded_singleline-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-scalar_block_folded_singleline: MB/s](./ryml-bm-emit-scalar_block_folded_singleline-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-scalar_block_folded_singleline-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-scalar_block_folded_singleline: CPU time](./ryml-bm-emit-scalar_block_folded_singleline-cmp-cpu_time_ms.png)](./ryml-bm-emit-scalar_block_folded_singleline-cmp-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------+
|                         emit benchmark: scalar_block_folded_singleline                        |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml.ievt         | 1075.75 | 128.35x | 12735.48% |          0.00 |       0.01x |     -99.22% |
| ryml.tree         | 1184.83 | 141.37x | 14037.01% |          0.00 |       0.01x |     -99.29% |
| fyaml_str_reserve |   47.67 |   5.69x |   468.73% |          0.11 |       0.18x |     -82.42% |
| fyaml_str         |   47.72 |   5.69x |   469.42% |          0.11 |       0.18x |     -82.44% |
| fyaml_ostream     |   46.48 |   5.55x |   454.58% |          0.11 |       0.18x |     -81.97% |
| yamlcpp_          |    8.38 |   1.00x |     0.00% |          0.63 |       1.00x |       0.00% |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
```


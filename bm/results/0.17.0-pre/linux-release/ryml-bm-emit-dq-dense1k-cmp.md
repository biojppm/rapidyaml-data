## emit benchmark: dq-dense1k

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-dq-dense1k-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-dq-dense1k-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: dq-dense1k

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-dq-dense1k-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-dq-dense1k-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dq-dense1k: MB/s](./ryml-bm-emit-dq-dense1k-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-dq-dense1k-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dq-dense1k: CPU time](./ryml-bm-emit-dq-dense1k-cmp-cpu_time_ms.png)](./ryml-bm-emit-dq-dense1k-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                                  emit benchmark: dq-dense1k                                  |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  511.84 |   3.35x |  234.89% |          2.41 |       0.30x |     -70.14% |
| ryml.tree         |  520.68 |   3.41x |  240.67% |          2.37 |       0.29x |     -70.65% |
| fyaml_str_reserve |   48.09 |   0.31x |  -68.54% |         25.66 |       3.18x |     217.83% |
| fyaml_str         |   48.37 |   0.32x |  -68.35% |         25.51 |       3.16x |     215.96% |
| fyaml_ostream     |   47.96 |   0.31x |  -68.62% |         25.73 |       3.19x |     218.65% |
| yamlcpp_          |  152.84 |   1.00x |    0.00% |          8.07 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```


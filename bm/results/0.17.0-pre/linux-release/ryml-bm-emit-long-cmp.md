## emit benchmark: long

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-long-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-long-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: long

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-long-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-long-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-long: MB/s](./ryml-bm-emit-long-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-long-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-long: CPU time](./ryml-bm-emit-long-cmp-cpu_time_ms.png)](./ryml-bm-emit-long-cmp-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------+
|                                      emit benchmark: long                                     |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml.ievt         | 1769.10 | 213.80x | 21279.83% |          0.45 |       0.00x |     -99.53% |
| ryml.tree         | 2449.69 | 296.05x | 29504.88% |          0.33 |       0.00x |     -99.66% |
| fyaml_str_reserve |   52.03 |   6.29x |   528.78% |         15.38 |       0.16x |     -84.10% |
| fyaml_str         |   52.23 |   6.31x |   531.16% |         15.32 |       0.16x |     -84.16% |
| fyaml_ostream     |   52.51 |   6.35x |   534.65% |         15.24 |       0.16x |     -84.24% |
| yamlcpp_          |    8.27 |   1.00x |     0.00% |         96.71 |       1.00x |       0.00% |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
```


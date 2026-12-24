## emit benchmark: scalar_plain_singleline

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-scalar_plain_singleline-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-scalar_plain_singleline-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: scalar_plain_singleline

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-scalar_plain_singleline-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-scalar_plain_singleline-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-scalar_plain_singleline: MB/s](./ryml-bm-emit-scalar_plain_singleline-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-scalar_plain_singleline-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-scalar_plain_singleline: CPU time](./ryml-bm-emit-scalar_plain_singleline-cmp-cpu_time_ms.png)](./ryml-bm-emit-scalar_plain_singleline-cmp-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------+
|                            emit benchmark: scalar_plain_singleline                            |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml.ievt         | 1053.02 | 125.33x | 12433.25% |          0.00 |       0.01x |     -99.20% |
| ryml.tree         | 1298.85 | 154.59x | 15359.17% |          0.00 |       0.01x |     -99.35% |
| fyaml_str_reserve |   49.01 |   5.83x |   483.32% |          0.10 |       0.17x |     -82.86% |
| fyaml_str         |   49.05 |   5.84x |   483.76% |          0.10 |       0.17x |     -82.87% |
| fyaml_ostream     |   47.95 |   5.71x |   470.76% |          0.10 |       0.18x |     -82.48% |
| yamlcpp_          |    8.40 |   1.00x |     0.00% |          0.56 |       1.00x |       0.00% |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
```


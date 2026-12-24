## emit benchmark: mid-config

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-mid-config-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-mid-config-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: mid-config

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-mid-config-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-mid-config-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-mid-config: MB/s](./ryml-bm-emit-mid-config-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-mid-config-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-mid-config: CPU time](./ryml-bm-emit-mid-config-cmp-cpu_time_ms.png)](./ryml-bm-emit-mid-config-cmp-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------+
|                                          emit benchmark: mid-config                                          |
+-------------------+--------------+--------------+----------------+---------------+-------------+-------------+
| function          |         MB/s |      MB/s(x) |        MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+--------------+--------------+----------------+---------------+-------------+-------------+
| ryml.ievt         |       650.09 |       76.96x |       7596.07% |          0.98 |       0.01x |     -98.70% |
| ryml.tree         |       674.18 |       79.81x |       7881.26% |          0.95 |       0.01x |     -98.75% |
| fyaml_str_reserve | 226622114.03 | 26828695.22x | 2682869422.19% |          0.00 |       0.00x |    -100.00% |
| fyaml_str         | 228160882.31 | 27010862.55x | 2701086155.06% |          0.00 |       0.00x |    -100.00% |
| fyaml_ostream     |  34349806.88 |  4066507.38x |  406650638.28% |          0.00 |       0.00x |    -100.00% |
| yamlcpp_          |         8.45 |        1.00x |          0.00% |         75.68 |       1.00x |       0.00% |
+-------------------+--------------+--------------+----------------+---------------+-------------+-------------+
```

